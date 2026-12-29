import argparse
import sys
from pathlib import Path

from .catalog import catalog
from .collection import discover, scaffold, validate
from .installation import DEFAULT_TARGET, manage


def parser():
    cli = argparse.ArgumentParser(prog="skills", description="Manage Grimoire skills")
    commands = cli.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="list skills by domain and name")
    commands.add_parser("validate", help="check skill structure and metadata")
    new = commands.add_parser("new", help="create an unfinished skill")
    new.add_argument("spec", metavar="DOMAIN/NAME")
    generate = commands.add_parser("catalog", help="generate docs/CATALOG.md")
    generate.add_argument("--check", action="store_true", help="check without writing")
    status = commands.add_parser("status", help="inspect local links")
    install = commands.add_parser("install", help="link selected skill folders")
    selection = install.add_mutually_exclusive_group(required=True)
    selection.add_argument("name", nargs="?")
    selection.add_argument("--domain")
    selection.add_argument("--all", action="store_true")
    uninstall = commands.add_parser("uninstall", help="remove one verified link")
    uninstall.add_argument("name")
    for command in (status, install, uninstall):
        command.add_argument(
            "--target-dir",
            type=Path,
            default=DEFAULT_TARGET,
            help=f"installation directory (default: {DEFAULT_TARGET})",
        )
    for command in (install, uninstall):
        command.add_argument("--dry-run", action="store_true", help="preview changes")
    return cli


def run(args, root: Path):
    action = args.command
    if action == "new":
        return scaffold(root, args.spec)
    paths = discover(root)
    if action in ("status", "install", "uninstall"):
        if action != "status" and args.name is not None:
            if args.name not in paths:
                raise ValueError(f"Unknown skill {args.name!r}. Run uv run skills list")
            paths = {args.name: paths[args.name]}
        elif action == "install" and args.domain is not None:
            paths = {n: p for n, p in paths.items() if p.parent.name == args.domain}
            if not paths:
                raise ValueError(
                    f"Unknown or empty domain {args.domain!r}. Run uv run skills list"
                )
        if action == "install":
            validate(paths)
        return manage(
            action,
            list(paths.values()),
            args.target_dir,
            getattr(args, "dry_run", False),
        )

    skills = validate(paths)
    if action == "catalog":
        catalog(root, skills, args.check)
    elif action == "validate":
        print(f"Validated {len(skills)} skills.")
    elif not skills:
        print("No skills available.")
    else:
        for skill in skills:
            print(
                f"{skill.domain}/{skill.name} — {' '.join(skill.description.split())}"
            )


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        run(args, Path(__file__).resolve().parents[2])
    except (OSError, ValueError, RuntimeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0
