#!/usr/bin/env python3
"""Install HiTechCloud blocks for Continue (standard library only, Python 3.9+).

Continue loads every YAML block in `.continue/<type>/` of the workspace and of `~/.continue/`, so nothing
has to be merged into config.yaml: this script only copies files.

Subcommands:
  project DIR   Copy the blocks, rules and skills into DIR/.continue/
  global        Copy them into ~/.continue/ (or $CONTINUE_GLOBAL_DIR)
  uninstall     Remove them again (global, or a project with --project DIR)

Options:
  --oauth       Use the OAuth variant of the MCP block instead of the personal access token one
  --model ID    Also install the AI Gateway model block with this model ID (from GET /models)
  --no-skills   Skip the rules and skills

Secrets are never written: put HITECHCLOUD_TOKEN (and HITECHCLOUD_AI_API_KEY) in ~/.continue/.env.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / ".continue"
MCP_BLOCK = "mcpServers/hitechcloud.yaml"
MODEL_BLOCK = "models/hitechcloud-ai-gateway.yaml"
RULE = "rules/hitechcloud.md"
MODEL_ID = re.compile(r"^[A-Za-z0-9._:/@+-]{1,200}$")


def global_dir() -> Path:
    if os.environ.get("CONTINUE_GLOBAL_DIR"):
        return Path(os.environ["CONTINUE_GLOBAL_DIR"])
    return Path(os.environ.get("HOME") or Path.home()) / ".continue"


def targets(base: Path) -> list[Path]:
    skills = [base / "skills" / s.name for s in sorted((SRC / "skills").iterdir())]
    return [base / MCP_BLOCK, base / MODEL_BLOCK, base / RULE, *skills]


def put(text: str, dest: Path, dry: bool) -> None:
    print(f"  write {dest}")
    if not dry:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")


def install(base: Path, oauth: bool, model: str | None, skills: bool, dry: bool) -> None:
    mcp_src = ROOT / "blocks" / "hitechcloud-oauth.yaml" if oauth else SRC / MCP_BLOCK
    put(mcp_src.read_text(encoding="utf-8"), base / MCP_BLOCK, dry)
    if model:
        if not MODEL_ID.match(model):
            raise SystemExit(f"invalid model ID {model!r}")
        text = (SRC / MODEL_BLOCK).read_text(encoding="utf-8").replace("model: your-model-id", f"model: {model}")
        put(text, base / MODEL_BLOCK, dry)
    if skills:
        put((SRC / RULE).read_text(encoding="utf-8"), base / RULE, dry)
        for skill in sorted((SRC / "skills").iterdir()):
            dest = base / "skills" / skill.name
            print(f"  copy skills/{skill.name} -> {dest}")
            if not dry:
                if dest.is_dir():
                    shutil.rmtree(dest)
                shutil.copytree(skill, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))


def uninstall(base: Path, dry: bool) -> None:
    for target in targets(base):
        if target.exists():
            print(f"  remove {target}")
            if dry:
                continue
            if target.is_dir():
                shutil.rmtree(target)
            else:
                target.unlink()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["project", "global", "uninstall"])
    parser.add_argument("directory", nargs="?", help="project: the project directory")
    parser.add_argument("--project", help="uninstall: project directory (default: global)")
    parser.add_argument("--oauth", action="store_true", help="use the OAuth MCP block (no token)")
    parser.add_argument("--model", help="install the AI Gateway model block with this model ID")
    parser.add_argument("--no-skills", action="store_true", help="skip rules and skills")
    parser.add_argument("--dry-run", action="store_true", help="show what would change")
    args = parser.parse_args(argv)

    if args.command == "uninstall":
        uninstall(Path(args.project).resolve() / ".continue" if args.project else global_dir(), args.dry_run)
        return 0
    if args.command == "project":
        if not args.directory:
            parser.error("project needs a directory")
        base = Path(args.directory).resolve() / ".continue"
    else:
        base = global_dir()
    print(f"Installing HiTechCloud blocks into {base}")
    install(base, args.oauth, args.model, not args.no_skills, args.dry_run)
    needed = [] if args.oauth else ["HITECHCLOUD_TOKEN=hbuat_..."]
    if args.model:
        needed.append("HITECHCLOUD_AI_API_KEY=sk-...")
    if needed:
        print(f"\nNext: add to {global_dir() / '.env'} (never commit it):\n  " + "\n  ".join(needed))
    print("Then reload Continue (or start `cn`).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
