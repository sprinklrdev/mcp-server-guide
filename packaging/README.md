# Packaging (not part of the Claude plugin listing)

- **`openai/`** — ChatGPT/Codex manifests with `extensions.com.openai` and OAuth client placeholder. Copied into release zips only; not required for Claude Code or claude.ai directory at repo root.
- **`mcp-config/`** — Internal source packs used when authoring `skills/`; not loaded by hosts at install time.
- **`build_codex_zip.py`** — Produces `dist/sprinklr-codex-plugin-<version>.zip` for OpenAI upload.

```bash
OPENAI_OAUTH_CLIENT_ID='your-chatgpt-client-id' python3 packaging/build_codex_zip.py
```

**claude.ai directory** (GitHub subfolder `claude-directory/`):

```bash
python3 packaging/sync_claude_directory.py
```