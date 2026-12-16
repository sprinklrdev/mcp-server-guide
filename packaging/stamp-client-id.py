#!/usr/bin/env python3
"""Replace the mcp.json OAuth clientId placeholder. Does not write the secret."""
import json
import sys
from pathlib import Path

PLACEHOLDER = "__OPENAI_OAUTH_CLIENT_ID__"

if len(sys.argv) != 3:
    sys.exit("usage: stamp-client-id.py <clientId> <mcp.json>")

client_id, path = sys.argv[1], Path(sys.argv[2])
if not client_id or client_id == PLACEHOLDER:
    sys.exit("refusing empty or placeholder clientId")

data = json.loads(path.read_text())
client = data["mcpServers"]["sprinklr"]["extensions"]["com.openai"]["auth"]["client"]
if client.get("clientId") != PLACEHOLDER:
    sys.exit(f"expected placeholder {PLACEHOLDER}, found {client.get('clientId')!r}")
client["clientId"] = client_id
path.write_text(json.dumps(data, indent=2) + "\n")
