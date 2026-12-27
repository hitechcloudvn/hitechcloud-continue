#!/usr/bin/env python3
"""Repository checks for hitechcloud-continue (the YAML itself is validated by the official
`config-yaml` CLI from @continuedev/config-yaml in CI).

1. Every block has name/version/schema v1, the MCP blocks point at the official URLs, and secrets are
   only referenced through ${{ secrets.* }} (no literal token).
2. The markdown rule has frontmatter with alwaysApply: true.
3. VERSION, block versions and CHANGELOG.md agree; skills folders match their names.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MCP_URL = "https://mcp.hitechcloud.vn/mcp"
GATEWAY = "https://ai-hub.hitechcloud.vn/gateway"
BLOCKS = [
    *sorted((ROOT / ".continue").glob("*/*.yaml")),
    *sorted((ROOT / "blocks").glob("*.yaml")),
]
errors: list[str] = []


def main() -> int:
    version = (ROOT / "VERSION").read_text().strip()
    for path in BLOCKS:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        for field in ("name:", f"version: {version}", "schema: v1"):
            if not re.search(rf"^{re.escape(field)}", text, re.MULTILINE):
                errors.append(f"{rel}: missing top-level '{field}'")
        for key in re.findall(r"apiKey:\s*(.+)", text):
            if not re.fullmatch(r"\$\{\{ secrets\.[A-Z_]+ \}\}", key.strip()):
                errors.append(f"{rel}: apiKey must be a ${{{{ secrets.NAME }}}} reference, got {key.strip()!r}")
        if "mcpServers:" in text and MCP_URL not in text and f"{GATEWAY}/mcp" not in text:
            errors.append(f"{rel}: MCP block must use {MCP_URL} or {GATEWAY}/mcp")
        if "models:" in text and f"apiBase: {GATEWAY}/v1" not in text:
            errors.append(f"{rel}: model block must use apiBase {GATEWAY}/v1")

    rule = (ROOT / ".continue" / "rules" / "hitechcloud.md").read_text(encoding="utf-8")
    if not rule.startswith("---\n") or "\nalwaysApply: true\n" not in rule.split("\n---\n", 1)[0] + "\n":
        errors.append(".continue/rules/hitechcloud.md: needs frontmatter with alwaysApply: true")

    if f"## [{version}]" not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
        errors.append(f"CHANGELOG.md has no entry for {version}")
    for skill in sorted((ROOT / ".continue" / "skills").iterdir()):
        if f"\nname: {skill.name}\n" not in (skill / "SKILL.md").read_text(encoding="utf-8"):
            errors.append(f".continue/skills/{skill.name}/SKILL.md: name does not match folder")
    for doc in ("README.md", "README.vi.md"):
        if MCP_URL not in (ROOT / doc).read_text(encoding="utf-8"):
            errors.append(f"{doc} does not mention {MCP_URL}")

    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    if not errors:
        print(f"All repository checks passed ({len(BLOCKS)} blocks).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
