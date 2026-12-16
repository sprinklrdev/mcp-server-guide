#!/usr/bin/env python3
"""Sync claude-directory/ for claude.ai plugin directory (strict allowlist subfolder)."""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "claude-directory"
README_SRC = Path(__file__).resolve().parent / "claude-directory" / "README.md"
CLAUDE_CONNECT = Path(__file__).resolve().parent / "claude-directory" / "connect-sprinklr-SKILL.md"
FORBIDDEN_RE = re.compile(
    r"skill_version|when_to_use|__OPENAI_OAUTH_CLIENT_ID__|client_secret|^_meta|client credentials",
    re.IGNORECASE | re.MULTILINE,
)
FORBIDDEN_FILENAMES = frozenset({"plugin.json", "mcp.json", "server.json"})


def read_version(argv_version: str | None) -> str:
    if argv_version:
        return argv_version.lstrip("v").strip()
    return ROOT.joinpath("VERSION").read_text().strip().lstrip("v")


def directory_plugin_json(version: str) -> dict:
    """Listing manifest for claude.ai directory (GitHub subfolder claude-directory/)."""
    return {
        "name": "sprinklr",
        "displayName": "Sprinklr",
        "description": "Sprinklr MCP connector and Agent Skills for Claude. OAuth remote server at mcp.sprinklr.com.",
        "version": version,
        "author": {"name": "Sprinklr", "url": "https://www.sprinklr.com"},
        "homepage": "https://www.sprinklr.com",
        "repository": "https://github.com/sprinklrdev/mcp-server-guide",
        "documentationUrl": "https://developer.sprinklr.com/guides/sprinklr-mcp",
        "supportUrl": "https://developer.sprinklr.com/guides/sprinklr-mcp",
        "privacyPolicyUrl": "https://sprinklr.com/privacy",
        "termsOfServiceUrl": "https://www.sprinklr.com/terms",
        "keywords": [
            "sprinklr",
            "mcp",
            "customer experience",
            "social listening",
            "social analytics",
            "customer care",
            "reporting",
            "dashboards",
            "voice of customer",
        ],
    }


def validate_skills_yaml(skills_dir: Path) -> None:
    for path in skills_dir.rglob("SKILL.md"):
        text = path.read_text(encoding="utf-8")
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
        if not m:
            raise SystemExit(f"missing frontmatter: {path}")
        block = m.group(1)
        if re.search(r"^\s+scopes:", block, re.MULTILINE):
            raise SystemExit(f"invalid indented scopes in frontmatter: {path}")


def main() -> None:
    version = read_version(sys.argv[1] if len(sys.argv) > 1 else None)

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    (OUT / ".claude-plugin").mkdir()
    shutil.copytree(ROOT / "skills", OUT / "skills")
    if CLAUDE_CONNECT.is_file():
        shutil.copy2(CLAUDE_CONNECT, OUT / "skills" / "connect-sprinklr" / "SKILL.md")

    icon_src = ROOT / "assets" / "icon.png"
    if not icon_src.is_file():
        raise SystemExit(f"missing {icon_src}")
    shutil.copy2(icon_src, OUT / ".claude-plugin" / "icon.png")
    shutil.copy2(ROOT / "LICENSE", OUT / "LICENSE")

    plugin_path = OUT / ".claude-plugin" / "plugin.json"
    plugin_path.write_text(json.dumps(directory_plugin_json(version), indent=2) + "\n")

    mcp_path = OUT / ".mcp.json"
    mcp_path.write_text(
        json.dumps(
            {
                "mcpServers": {
                    "sprinklr": {
                        "type": "http",
                        "url": "https://mcp.sprinklr.com/mcp",
                    }
                }
            },
            indent=2,
        )
        + "\n"
    )

    if README_SRC.is_file():
        shutil.copy2(README_SRC, OUT / "README.md")

    validate_skills_yaml(OUT / "skills")

    for path in OUT.rglob("*"):
        if path.is_file():
            if path.name in FORBIDDEN_FILENAMES and path.parent == OUT:
                raise SystemExit(f"forbidden at claude-directory root: {path.name}")
            if path.suffix == ".py":
                raise SystemExit(f"forbidden python file in claude-directory: {path}")
            if FORBIDDEN_RE.search(path.read_text(encoding="utf-8", errors="ignore")):
                raise SystemExit(f"forbidden content in {path}")

    print(f"synced {OUT}/ — set directory plugin root to claude-directory")


if __name__ == "__main__":
    main()