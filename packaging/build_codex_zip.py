#!/usr/bin/env python3
"""Build ChatGPT / Codex plugin zip (OpenAI manifests + skills). Not used for claude.ai directory."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPENAI_DIR = Path(__file__).resolve().parent / "openai"
PLACEHOLDER = "__OPENAI_OAUTH_CLIENT_ID__"
SECRET_RE = re.compile(r'"client_secret"\s*:|"clientSecret"\s*:')


def read_version(argv_version: str | None) -> str:
    if argv_version:
        return argv_version.lstrip("v").strip()
    return ROOT.joinpath("VERSION").read_text().strip().lstrip("v")


def check_versions(version: str) -> None:
    manifests = [
        ROOT / "plugin.json",
        ROOT / ".codex-plugin" / "plugin.json",
        ROOT / ".claude-plugin" / "plugin.json",
    ]
    for path in manifests:
        data = json.loads(path.read_text())
        found = data.get("version", "")
        if found != version:
            raise SystemExit(f"version mismatch: {path} has {found!r}, VERSION is {version!r}")


def stamp_version(version: str, path: Path) -> None:
    data = json.loads(path.read_text())
    data["version"] = version
    path.write_text(json.dumps(data, indent=2) + "\n")


def stamp_client_id(client_id: str, path: Path) -> None:
    data = json.loads(path.read_text())
    client = data["mcpServers"]["sprinklr"]["extensions"]["com.openai"]["auth"]["client"]
    if client.get("clientId") != PLACEHOLDER:
        raise SystemExit(f"expected placeholder {PLACEHOLDER}, found {client.get('clientId')!r}")
    client["clientId"] = client_id
    path.write_text(json.dumps(data, indent=2) + "\n")


def main() -> None:
    version = read_version(sys.argv[1] if len(sys.argv) > 1 else None)
    check_versions(version)

    out = ROOT / "dist" / "codex"
    zip_path = ROOT / "dist" / f"sprinklr-codex-plugin-{version}.zip"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    shutil.copy2(OPENAI_DIR / "plugin.json", out / "plugin.json")
    shutil.copy2(OPENAI_DIR / "mcp.json", out / "mcp.json")
    codex_overlay = ROOT / ".codex-plugin"
    shutil.copytree(codex_overlay, out / ".codex-plugin")
    shutil.copytree(ROOT / "skills", out / "skills")
    shutil.copytree(ROOT / "assets", out / "assets")

    stamp_version(version, out / "plugin.json")
    stamp_version(version, out / ".codex-plugin" / "plugin.json")

    client_id = os.environ.get("OPENAI_OAUTH_CLIENT_ID", "").strip()
    if client_id:
        stamp_client_id(client_id, out / "mcp.json")
    else:
        print(
            "zip keeps clientId placeholder __OPENAI_OAUTH_CLIENT_ID__ "
            "(set OPENAI_OAUTH_CLIENT_ID to stamp for ChatGPT upload)",
            file=sys.stderr,
        )

    for path in out.rglob("*"):
        if path.is_file() and SECRET_RE.search(path.read_text(errors="ignore")):
            raise SystemExit(f"client secret value found in {path}")

    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in sorted(out.rglob("*")):
            if file.is_file() and file.name != ".DS_Store":
                zf.write(file, file.relative_to(out))

    subprocess.run(["unzip", "-l", str(zip_path)], check=True)
    print(f"wrote {zip_path}")


if __name__ == "__main__":
    main()