"""Portable skill discovery, validation and authoring."""

import re
from dataclasses import dataclass
from pathlib import Path
from string import Template

import yaml


@dataclass(frozen=True)
class Skill:
    path: Path
    description: str

    @property
    def name(self):
        return self.path.name

    @property
    def domain(self):
        return self.path.parent.name


def check_name(value: str, *, domain=False):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value):
        raise ValueError(f"{value!r} must use lowercase ASCII kebab-case")
    if not domain and len(value) > 64:
        raise ValueError(f"{value!r} exceeds 64 characters")


def folders(parent: Path, *, domains=False):
    if parent.is_symlink() or not parent.is_dir():
        raise ValueError(f"{parent}: expected a real directory")
    for item in sorted(parent.iterdir()):
        if item.name.startswith("."):
            continue
        if item.is_symlink():
            raise ValueError(f"{item}: source symlinks are not allowed here")
        if item.name.lower() in {"readme", "readme.md"} and item.is_file():
            continue
        if not item.is_dir():
            raise ValueError(f"{item}: expected skills/<domain>/<name>/SKILL.md")
        try:
            check_name(item.name, domain=domains)
        except ValueError as error:
            raise ValueError(f"{item}: {error}") from error
        yield item


def discover(root: Path) -> dict[str, Path]:
    paths = {}
    for domain in folders(root / "skills", domains=True):
        for path in folders(domain):
            if path.name in paths:
                raise ValueError(f"{path}: duplicate name also in {paths[path.name]}")
            paths[path.name] = path
    return paths


def read_skill(path: Path) -> Skill:
    manifest = path / "SKILL.md"
    if manifest.is_symlink() or not manifest.is_file():
        raise ValueError("expected a regular SKILL.md file")
    content = manifest.read_text(encoding="utf-8")
    lines = content.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("enclose YAML front matter between --- lines")
    end = lines.index("---", 1)
    metadata = yaml.safe_load("\n".join(lines[1:end]))
    if not isinstance(metadata, dict):
        raise TypeError("front matter must be a YAML mapping")
    name = metadata.get("name")
    if not isinstance(name, str) or name != path.name:
        raise ValueError(f"name must be the string {path.name!r}")
    description = metadata.get("description")
    if (
        not isinstance(description, str)
        or not description.strip()
        or len(description) > 1024
    ):
        raise ValueError("description must be a nonblank string of 1–1024 characters")
    if "[TODO" in content:
        raise ValueError("complete all [TODO] template prompts")
    body = re.sub(r"<!--.*?-->", "", "\n".join(lines[end + 1 :]), flags=re.DOTALL)
    if not any(
        any(c.isalnum() for c in line)
        for line in body.splitlines()
        if not line.lstrip().startswith("#")
    ):
        raise ValueError("add instructions below the front matter")
    return Skill(path, description.strip())


def validate(paths: dict[str, Path]) -> list[Skill]:
    errors = []
    skills = []
    for path in paths.values():
        try:
            skills.append(read_skill(path))
        except (TypeError, ValueError, yaml.YAMLError, RecursionError) as error:
            errors.append(f"{path / 'SKILL.md'}: {error}")
    if errors:
        raise ValueError("\n".join(errors))
    return skills


def scaffold(root: Path, spec: str):
    if spec.count("/") != 1:
        raise ValueError("expected <domain>/<name>")
    domain, name = spec.split("/")
    check_name(domain, domain=True)
    check_name(name)
    paths = discover(root)
    if name in paths:
        raise ValueError(f"{paths[name]}: skill already exists")
    template = root / "templates/skill/SKILL.md.tmpl"
    content = Template(template.read_text(encoding="utf-8")).substitute(name=name)
    path = root / "skills" / domain / name
    path.mkdir(parents=True)
    manifest = path / "SKILL.md"
    manifest.write_text(content, encoding="utf-8")
    print(f"Created {manifest}. Replace each [TODO], then run uv run skills validate.")
