"""Install the bundled skill locally. No downloads, package managers or overwrites."""
import argparse
import os
from pathlib import Path
import shutil
import sys

NAME = "ui-polish-kit"
SOURCE = Path(__file__).resolve().parent / "skills" / NAME


def install():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", choices=["codex", "claude", "both"], default="both")
    dest = parser.add_mutually_exclusive_group(required=True)
    dest.add_argument("--project", type=Path, help="Existing project directory")
    dest.add_argument("--user", action="store_true", help="Install for this user")
    args = parser.parse_args()
    if args.user:
        bases = {"codex": Path(os.getenv("CODEX_HOME") or Path.home() / ".codex"),
                 "claude": Path(os.getenv("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")}
    else:
        root = args.project.expanduser().resolve()
        if not root.is_dir():
            parser.error("Project directory must exist")
        bases = {"codex": root / ".agents", "claude": root / ".claude"}
    targets = set()
    for client, base in bases.items():
        if args.client not in (client, "both"):
            continue
        target = base / "skills" / NAME
        if args.project and not target.resolve().is_relative_to(root):
            parser.error(f"Target escapes the project: {target}")
        if target.exists() or target.is_symlink():
            parser.error(f"Already exists, nothing installed: {target}")
        targets.add(target)
    if not (SOURCE / "SKILL.md").is_file() or any(p.is_symlink() for p in SOURCE.rglob("*")):
        parser.error("Expected a complete, self-contained skill folder")
    for target in sorted(targets):
        shutil.copytree(SOURCE, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        print(f"Installed {target}")


if __name__ == "__main__":
    try:
        install()
    except OSError as error:
        sys.exit(str(error))
