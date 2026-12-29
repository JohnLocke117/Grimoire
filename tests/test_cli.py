import re
import shutil
from pathlib import Path

import pytest

from grimoire import cli


@pytest.fixture
def repo(tmp_path, monkeypatch, capsys):
    root = tmp_path.resolve() / "checkout"
    target = tmp_path.resolve() / "links"
    (root / "skills").mkdir(parents=True)
    (root / "skills/README.md").touch()
    shutil.copytree(Path(cli.__file__).parents[2] / "templates", root / "templates")
    monkeypatch.setattr(cli, "__file__", str(root / "src/grimoire/cli.py"))
    monkeypatch.setenv("HOME", str(tmp_path))

    def invoke(*args, fail=False):
        if args[0] in ("status", "install", "uninstall"):
            args = (*args, "--target-dir", str(target))
        result = cli.main(list(args))
        output = capsys.readouterr()
        assert result == int(fail), output
        return output.err if fail else output.out

    return root, target, invoke


def fixture_skill(root, spec="demo/alpha"):
    folder = root / "skills" / spec
    folder.mkdir(parents=True, exist_ok=True)
    manifest = folder / "SKILL.md"
    manifest.write_text(
        f"---\nname: {folder.name}\ndescription: Test {folder.name}\n---\nPrint a test message.\n"
    )
    return manifest


def test_lifecycle(repo):
    root, target, run = repo
    catalog = root / "docs/CATALOG.md"
    assert "No skills" in run("list")
    assert "No skills" in run("status")
    run("validate")
    run("catalog", "--check", fail=True)
    assert not catalog.exists()
    run("catalog")
    assert "No skills" in catalog.read_text()
    run("catalog", "--check")
    run("install", "--all")
    run("install", "unknown", fail=True)
    run("install", "--domain", "demo", fail=True)
    assert not target.exists()

    run("new", "demo/alpha")
    src = root / "skills/demo/alpha"
    assert 'name: "alpha"' in (src / "SKILL.md").read_text()
    assert "TODO" in run("validate", fail=True)
    run("install", "alpha", fail=True)
    assert not target.exists()
    manifest = fixture_skill(root)
    run("new", "demo/alpha", fail=True)
    run("new", "other/alpha", fail=True)
    run("validate")
    before = catalog.read_bytes()
    run("catalog", "--check", fail=True)
    assert catalog.read_bytes() == before
    run("catalog")
    run("catalog", "--check")
    link = re.search(r"\[alpha\]\((.*?)\)", catalog.read_text())[1]
    assert (catalog.parent / link).resolve() == manifest
    assert "absent" in run("status")
    run("install", "alpha", "--dry-run")
    assert not target.exists()
    run("install", "alpha")
    run("install", "alpha")
    assert "installed" in run("status")
    installed = target / "alpha"
    assert installed.is_symlink() and installed.resolve() == src
    manifest.write_text(manifest.read_text() + "Edited.\n")
    assert "Edited." in (installed / "SKILL.md").read_text()
    run("uninstall", "alpha", "--dry-run")
    assert installed.is_symlink()
    run("uninstall", "alpha")
    run("uninstall", "alpha")
    assert not installed.is_symlink() and manifest.is_file()


def test_batch(repo):
    root, target, run = repo
    for spec in ["zeta/last", "demo/beta", "demo/alpha"]:
        fixture_skill(root, spec)
    fixture_skill(root, "demo/alpha/references/nested")
    (root / "skills/.ignored").touch()
    assert run("list").splitlines() == [
        "demo/alpha — Test alpha",
        "demo/beta — Test beta",
        "zeta/last — Test last",
    ]
    run("catalog")
    data = (root / "docs/CATALOG.md").read_text()
    assert data.index("[alpha]") < data.index("[beta]") < data.index("[last]")
    run("install", "--domain", "demo")
    assert sorted(p.name for p in target.iterdir()) == ["alpha", "beta"]
    run("install", "--all")
    assert (target / "last").is_symlink()
    for name in ("alpha", "beta", "last"):
        run("uninstall", name)
    assert not list(target.iterdir())


@pytest.mark.parametrize(
    "kind", ["foreign", "dangling", "file", "directory", "indirect"]
)
def test_conflict(repo, kind):
    root, target, run = repo
    fixture_skill(root)
    src = fixture_skill(root, "demo/beta").parent
    target.mkdir()
    conflict = target / "beta"
    if kind == "file":
        conflict.write_text("keep")
    elif kind == "directory":
        conflict.mkdir()
    elif kind == "indirect":
        (root / "alias").symlink_to(src)
        conflict.symlink_to(root / "alias")
    else:
        conflict.symlink_to(root / kind if kind == "dangling" else root)
    assert ("broken" if kind == "dangling" else "conflicting") in run(
        "status", fail=True
    )
    assert str(conflict) in run("install", "--all", fail=True)
    assert not (target / "alpha").is_symlink()
    run("uninstall", "beta", fail=True)
    if kind == "file":
        assert conflict.read_text() == "keep"
    elif kind == "directory":
        assert conflict.is_dir()
    else:
        assert conflict.is_symlink()


@pytest.mark.parametrize(
    "spec",
    [
        "../escape",
        "/absolute",
        "x/../y",
        "x/..",
        "x/",
        "x",
        "x//y",
        "Bad/name",
        "x/a--b",
        "x/" + "a" * 65,
    ],
)
def test_bad_spec(repo, spec):
    root, _, run = repo
    run("new", spec, fail=True)
    assert [p.name for p in (root / "skills").iterdir()] == ["README.md"]
    assert not (root / "escape").exists()


@pytest.mark.parametrize(
    "content",
    [
        "no yaml",
        "---\n[bad\n---\nRead.",
        "---\n- array\n---\nRead.",
        "---\nname: beta\n---\nRead.",
        "---\nname: 3\ndescription: Test\n---\nRead.",
        "---\nname: wrong\ndescription: Test\n---\nRead.",
        "---\nname: beta\ndescription: false\n---\nRead.",
        "---\nname: beta\ndescription: '  '\n---\nRead.",
        "---\nname: beta\ndescription: " + "x" * 1025 + "\n---\nRead.",
        "---\nname: beta\ndescription: Test\n---\n# Heading\n<!-- incomplete -->",
    ],
)
def test_invalid_manifest(repo, content):
    root, target, run = repo
    fixture_skill(root)
    bad = fixture_skill(root, "demo/beta")
    bad.write_text(content)
    assert str(bad) in run("validate", fail=True)
    run("install", "--all", fail=True)
    assert not target.exists()


def test_structure(repo):
    root, _, run = repo
    manifest = fixture_skill(root)
    duplicate = fixture_skill(root, "other/alpha")
    assert "duplicate" in run("validate", fail=True)
    duplicate.parent.rename(root / "skills/other/Bad_name")
    run("validate", fail=True)
    (root / "skills/other/Bad_name").rename(root / "skills/other/beta")
    manifest.unlink()
    assert str(manifest) in run("validate", fail=True)
    manifest.symlink_to(root / "skills/other/beta/SKILL.md")
    assert str(manifest) in run("validate", fail=True)
    misplaced = root / "skills/demo/SKILL.md"
    misplaced.touch()
    assert str(misplaced) in run("validate", fail=True)


def test_external_source(repo):
    root, target, run = repo
    target.mkdir()
    (root / "skills/demo").symlink_to(target)
    run("new", "demo/alpha", fail=True)
    run("validate", fail=True)
    assert not list(target.iterdir())
