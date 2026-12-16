# <img src="assets/icon.png" alt="" width="32" height="32"> Sprinklr MCP Server Guide

Connect Claude, ChatGPT, or Codex to Sprinklr over the remote MCP server at `https://mcp.sprinklr.com/mcp`. Sign-in uses Sprinklr OAuth (browser). After login you pick environment and product scope (Social, Ads, Listening, Voice, Service Analytics, Context). Tools are scoped to that choice.

This public repo follows the same layout as [Figma’s mcp-server-guide](https://github.com/figma/mcp-server-guide): **one tree at the repo root** with thin per-host manifests (`.claude-plugin/`, `.mcp.json`, `mcp.json`, root `plugin.json`) and shared `skills/`. OpenAI-specific listing metadata and OAuth client placeholders live under **`packaging/openai/`** and ship only in Codex/ChatGPT release zips.

## ChatGPT / Codex (OpenAI)

Do not commit real OAuth client ids or secrets. ChatGPT uses a **pre-registered** confidential client (`client_secret_post`). Build a zip from `packaging/openai/`:

```bash
OPENAI_OAUTH_CLIENT_ID='your-chatgpt-client-id' python3 packaging/build_codex_zip.py
```

Without `OPENAI_OAUTH_CLIENT_ID`, the zip keeps the `__OPENAI_OAUTH_CLIENT_ID__` placeholder (fine for local Codex; ChatGPT upload needs the stamped id). Enter the client secret only in the ChatGPT dashboard.

Root **`mcp.json`** in git is HTTP-only (directory-safe). The zip uses **`packaging/openai/mcp.json`** (streamable-http + OpenAI OAuth block).

**ChatGPT**

1. Plugins → **+** → **Add custom MCP server**, or install the release zip.
2. Server URL: `https://mcp.sprinklr.com/mcp`.
3. Complete OAuth, then pick environment and scope on the Sprinklr picker.

**Codex**

```bash
codex plugin marketplace add sprinklrdev/mcp-server-guide
```

For full OpenAI interface metadata, use a release zip from `packaging/build_codex_zip.py`, not a raw clone of this repo alone.

## Claude Code

```bash
claude plugin marketplace add sprinklrdev/mcp-server-guide
claude plugin install sprinklr@sprinklr
```

Claude loads **`.mcp.json`**. On first tool use, complete OAuth in the browser, then pick env + scope.

### Manual MCP only

```bash
claude mcp add --transport http sprinklr https://mcp.sprinklr.com/mcp
```

## Claude.ai plugin directory (UI submission)

In the **directory UI**, connect the GitHub repo and set the plugin **subfolder** to **`claude-directory`** (do not use repo root `/` — that path includes `packaging/` and OpenAI files the validator rejects).

| Directory UI field | Value |
| --- | --- |
| GitHub repo | `sprinklrdev/mcp-server-guide` |
| Plugin root / subfolder | **`claude-directory`** |

You do not upload a zip; the UI reads `main` from that subfolder. Before pushing skill changes, maintainers run `python3 packaging/sync_claude_directory.py` and commit `claude-directory/` so **Re-validate** in the UI sees updates.

**Claude Code** (`claude plugin marketplace add`) still installs from the **repo root**, not this subfolder.

## Claude Desktop / claude.ai connector

1. Add a custom connector with URL `https://mcp.sprinklr.com/mcp` (Streamable HTTP).
2. Allow the OAuth redirect when prompted (`https://claude.ai/api/mcp/auth_callback` is allowlisted on the gateway).
3. Finish env + scope on the Sprinklr picker, then confirm tools appear.

## What you get

| Scope | Typical tools |
| --- | --- |
| **social** | `search_reports`, `search_fields`, `lookup_values`, `fetch_widget_data`, `get_entity_info`, `fetch_sampled_comments`, dashboards |
| **ads** | reporting + dashboards (PAID engines) |
| **listening** | `search_listening_entity`, `research_query_metrics`, reporting lookup |
| **voice** | campaign/segment tools + reporting |
| **service-analytics** | reporting + `search_knowledge_base` |
| **context** | `me_get_current_user` |

Gateway names are `{scope}_{tool}` (for example `social_fetch_widget_data`). Use the skills in `skills/` for how to call them.

## Skills in this plugin

Skills follow the [Agent Skills](https://agentskills.io/specification) layout: `skills/<name>/SKILL.md` with YAML `name` + `description`. Optional `references/` holds scope `settings.json` / `prompts.json`. Authoring copies live in `packaging/mcp-config/`.

| Skill | Role |
| --- | --- |
| `connect-sprinklr` | OAuth / env / scope |
| `social`, `ads`, `voice`, `service-analytics` | Scope instructions |
| `social-reporting-query`, `ads-reporting-query`, `ads-query` | Widget-request playbooks |
| `dashboard-reporting`, `domain-social`, `widget-row-identities` | Social (and ads where noted) |
| `campaign-queries`, `voice-campaign-reporting` | Voice |
| `service-analytics-*` | Service Analytics |

## Other clients

### Cursor

```json
{
  "mcpServers": {
    "sprinklr": {
      "url": "https://mcp.sprinklr.com/mcp"
    }
  }
}
```

### VS Code

Add an HTTP MCP server with URL `https://mcp.sprinklr.com/mcp` and id `sprinklr`.

## Prompting

- Stay in the **scope you authorized**. Social reporting is not Ads; Listening is not Social posts.
- Discover reports and field refs with tools. Do not invent field unique keys or entity IDs.
- For inbound **comment text**, use `fetch_sampled_comments`. For **counts**, use `fetch_widget_data`.

## Repo layout

```
plugin.json                # thin portable identity (Figma-style)
mcp.json                   # HTTP MCP URL (hosts that read root mcp.json)
.mcp.json                  # Claude MCP + optional _meta icon
.claude-plugin/            # Claude Code + directory manifest
.codex-plugin/             # Codex overlay (full UI in release zip)
.github/plugin/            # GitHub plugin manifest stub
packaging/openai/          # ChatGPT/Codex-only plugin.json + mcp.json
packaging/mcp-config/      # skill authoring source (not loaded by clients)
packaging/build_codex_zip.py
packaging/sync_claude_directory.py
claude-directory/              # directory listing only (generated)
skills/<name>/SKILL.md
assets/
LICENSE
server.json
```

## License

See [LICENSE](LICENSE). Do not publish customer data from MCP tool results.