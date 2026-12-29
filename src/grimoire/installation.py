"""Local Codex links. Inspect the final path component without dereferencing it."""

import os
from pathlib import Path

DEFAULT_TARGET = Path("~/.agents/skills")


def state(link: Path, source: Path) -> str:
    if link.is_symlink():
        if not link.exists():
            return "broken"
        destination = link.parent / link.readlink()
        if Path(os.path.abspath(destination)) == source and link.resolve() == source:
            return "installed"
        return "conflicting"
    return "conflicting" if link.exists() else "absent"


def manage(action: str, sources: list[Path], target: Path, dry_run=False):
    if not sources:
        print("No skills available.")
        return
    target = target.expanduser()
    if (target.exists() or target.is_symlink()) and not target.is_dir():
        raise ValueError(f"{target}: expected a target directory")
    target = target.resolve()
    if target.is_relative_to(sources[0].parent.parent):
        raise ValueError(f"{target}: choose a target outside the skills tree")

    changes = []
    conflicts = []
    for source in sources:
        link = target / source.name
        status = state(link, source)
        if action == "status":
            print(f"{source.name}: {status} ({link})")
        if status in ("broken", "conflicting"):
            conflicts.append(f"{link}: {status}, inspect and resolve manually")
        elif (action, status) in {("install", "absent"), ("uninstall", "installed")}:
            changes.append((link, source))
        elif action != "status":
            print(f"{link}: already {status}")
    if conflicts:
        raise ValueError("\n".join(conflicts))

    for link, source in changes:
        if dry_run:
            print(f"Would {action} {link} -> {source}")
        elif action == "install":
            target.mkdir(parents=True, exist_ok=True)
            link.symlink_to(source, target_is_directory=True)
            print(f"Installed {link} -> {source}")
        else:
            if state(link, source) != "installed":
                raise ValueError(f"{link}: changed during uninstall")
            link.unlink()
            print(f"Removed {link}")
