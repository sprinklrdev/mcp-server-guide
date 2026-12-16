# Sprinklr MCP for Claude

Bring **Sprinklr customer intelligence** into Claude: social and ads reporting, listening, voice campaigns, and service analytics — using the same permissions you already have in Sprinklr. Ask in plain language; answers are grounded in your live Sprinklr data.

**Server:** `https://mcp.sprinklr.com/mcp` (remote MCP, OAuth). This package contains **no API keys or customer data** — only connector metadata and Agent Skills playbooks.

## Install and connect

1. Install this plugin from the Claude directory (or enable the Sprinklr connector in Claude).
2. Open **Connectors**, connect **Sprinklr**, and sign in with your Sprinklr account in the browser.
3. Choose **environment** and **product scope** on the Sprinklr picker (Social, Ads, Listening, Voice, Service Analytics, or Context).
4. Start a **new chat** if tools do not appear after connecting.

Read-only by design: the connector analyzes data in Sprinklr; it does not publish, reply, or change anything in your tenant.

## What you can ask

| Scope | Examples |
| --- | --- |
| **Social** | Post and account metrics, comment themes, dashboards |
| **Ads** | Paid performance reporting and dashboards |
| **Listening** | Topics, mention research, listening metrics |
| **Voice** | Campaign and segment reporting |
| **Service Analytics** | Cases, CSAT, handle time, knowledge search |
| **Context** | Current user / workspace context |

Tools appear as `{scope}_{name}` (for example `social_fetch_widget_data`). Stay in the scope you selected at login.

## Skills included

Agent Skills in `skills/` teach Claude how to build reporting requests, read dashboards, and route questions to the right tools. Load `connect-sprinklr` if auth or scope issues come up.

## Help

- **Documentation:** [Sprinklr MCP guide](https://developer.sprinklr.com/guides/sprinklr-mcp)
- **Support:** tickets@sprinklr.com
- **Website:** [sprinklr.com](https://www.sprinklr.com)