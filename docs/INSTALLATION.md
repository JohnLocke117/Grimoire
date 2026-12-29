# Local Codex installation

From the checkout root run `uv sync --locked`, then `uv run skills list`.
Review a skill and any bundled scripts before installing. The examples use
the skill `create-handoff` in the workflow domain.

```sh
uv run skills status
uv run skills install create-handoff --dry-run
uv run skills install create-handoff
uv run skills status
```

Alternatively, select a group with `uv run skills install --domain workflow`
or `uv run skills install --all`. An empty collection makes `--all` a no-op.
An unknown name or empty domain is an error.

Each link at `~/.agents/skills/<name>` points to the complete skill directory.
Append `--target-dir PATH` to status, install or uninstall to use another
directory. Use the same target each time. Custom directories may be outside
Codex discovery. Status and dry runs leave the target untouched.

## Discovery and updates

In Codex CLI, check `/skills` or type `$` to look for the installed name.
Source edits are readable immediately through the link. If the selector is
stale, start a fresh session or restart Codex. See the
[Codex skills guide](https://developers.openai.com/codex/skills/).
Local installation does not transfer files to ChatGPT or other machines.

With a configured upstream, review incoming changes and run `git pull --ff-only`,
`uv sync --locked`, `uv run skills validate` and `uv run skills status`.
Existing links pick up in-place updates. Install new skills explicitly.

## Conflicts, uninstalling and moves

Status covers known names only. An absent link can be installed, and repeating
a correct installation is harmless. A conflicting entry or broken link causes
a nonzero exit and blocks the batch before any links are created. Inspect the
reported path with `ls -ld` and, for a link, `readlink`. Preserve unrelated
entries. Choose another target or resolve ownership manually before retrying.

```sh
uv run skills uninstall create-handoff --dry-run
uv run skills uninstall create-handoff
```

Uninstall removes only a direct link to this checkout's expected skill folder.
The source remains intact. Repeating uninstall for an absent known skill is safe.

Before moving the checkout, renaming a skill or pulling a removal, uninstall
affected links while the old paths still exist. After a move, run
`uv sync --locked` in the new location and reinstall. If already moved, verify
each stale link's old destination manually before removing the link itself.
