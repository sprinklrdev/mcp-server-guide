---
name: connect-sprinklr
description: "Connect Claude to Sprinklr MCP (OAuth, environment, product scope). Use when the user cannot see Sprinklr tools, auth fails, or they ask how to install or reconnect Sprinklr."
---
# Connect Sprinklr MCP

Remote server: `https://mcp.sprinklr.com/mcp` (Streamable HTTP + OAuth). Sign-in runs in the browser through Claude; this plugin stores **no API keys or tokens** on disk.

Docs: `https://developer.sprinklr.com/guides/sprinklr-mcp`. Support: `tickets@sprinklr.com`.

## Claude (this plugin)

1. Install or enable the Sprinklr connector in Claude and open **Connectors**.
2. Connect **sprinklr** and finish Sprinklr login in the browser.
3. Pick **environment** and **product scope** on the Sprinklr picker, then start a new chat if tools do not appear.

## First tool call

1. Claude starts OAuth. Sign in to Sprinklr in the browser.
2. Pick **environment** and **product scope** on the Sprinklr picker.
3. Tools appear as `{scope}_{name}` (example: `social_search_reports`).

If tools are missing: reconnect, confirm OAuth finished, and confirm the scope matches the question (Social vs Ads vs Listening vs Voice vs Service Analytics).

## Scope routing

| User intent | Scope to authorize |
| --- | --- |
| Owned social posts, comments, inbound/outbound | `social` |
| Paid / ads hierarchy | `ads` |
| Listening topics, mention research | `listening` |
| Voice campaigns / dialer | `voice` |
| Contact-center analytics | `service-analytics` |
| Who am I | `context` |

Do not call tools from a scope that was not selected. Ask the user to reconnect with the right scope instead of guessing another product's engines.