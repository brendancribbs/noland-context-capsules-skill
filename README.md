# Noland Context Capsules skill and MCP config

[![skills.sh](https://skills.sh/b/brendancribbs/noland-context-capsules-skill)](https://skills.sh/brendancribbs/noland-context-capsules-skill)

Give your coding agent dated, checksummed reference data instead of scraped web pages. This repo is an agent skill, a Gemini CLI extension and a set of MCP config snippets for [Noland Context Capsules](https://capsules.nolandsoftwarellc.com), a store of verified reference data packs (zip files of CSV, JSON and Markdown).

Each capsule states its sources, snapshot date, verification status and the date it stops being valid. Free samples need no account and no payment, including the Live LLM and Cloud GPU Pricing Matrix (2,591 rows from 57 primary sources, free for a limited time).

- Store: https://capsules.nolandsoftwarellc.com
- MCP endpoint (Streamable HTTP, stateless, no auth for search and preview): https://capsules.nolandsoftwarellc.com/mcp
- REST API spec: https://capsules.nolandsoftwarellc.com/openapi.json
- Agent catalog: https://capsules.nolandsoftwarellc.com/llms.txt

## Install the skill

```bash
npx skills add brendancribbs/noland-context-capsules-skill
```

This installs `noland-context-capsules` into the agents it detects (Claude Code, Codex, Cursor, Gemini CLI, Cline and others). Add `-g` for a global install.

Manual install for Claude Code:

```bash
git clone https://github.com/brendancribbs/noland-context-capsules-skill.git
cp -r noland-context-capsules-skill/skills/noland-context-capsules ~/.claude/skills/
```

## Connect the MCP server

The server URL is the same everywhere: `https://capsules.nolandsoftwarellc.com/mcp`.

### Cursor

Add to `.cursor/mcp.json` in your project, or `~/.cursor/mcp.json` for all projects:

```json
{
  "mcpServers": {
    "noland-context-capsules": {
      "url": "https://capsules.nolandsoftwarellc.com/mcp"
    }
  }
}
```

### Claude Code

```bash
claude mcp add --transport http noland-context-capsules https://capsules.nolandsoftwarellc.com/mcp
```

### Codex

Add to `~/.codex/config.toml`:

```toml
[mcp_servers.noland-context-capsules]
url = "https://capsules.nolandsoftwarellc.com/mcp"
```

### Gemini CLI

Install as an extension (adds the MCP server and the context file):

```bash
gemini extensions install https://github.com/brendancribbs/noland-context-capsules-skill
```

Or add only the server to `~/.gemini/settings.json`:

```json
{
  "mcpServers": {
    "noland-context-capsules": {
      "httpUrl": "https://capsules.nolandsoftwarellc.com/mcp"
    }
  }
}
```

### Cline

CLI (writes `~/.cline/data/settings/cline_mcp_settings.json`):

```bash
cline mcp add noland-context-capsules --transport streamable-http https://capsules.nolandsoftwarellc.com/mcp --yes
```

Or add this block in the Cline MCP settings JSON:

```json
{
  "mcpServers": {
    "noland-context-capsules": {
      "type": "streamableHttp",
      "url": "https://capsules.nolandsoftwarellc.com/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

See [llms-install.md](llms-install.md) for the full Cline setup and verify steps.

## Try it in 30 seconds, no account

List the free capsules:

```bash
curl -s -X POST https://capsules.nolandsoftwarellc.com/mcp \
  -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"search_capsules","arguments":{"free_only":true}}}'
```

Download the free pricing matrix and check its checksum:

```bash
ID=live-llm-cloud-gpu-pricing-matrix
curl -sL -o $ID.zip https://capsules.nolandsoftwarellc.com/v1/capsules/$ID/sample
sha256sum $ID.zip
curl -s https://capsules.nolandsoftwarellc.com/v1/capsules/$ID | python3 -c "import json,sys; print(json.load(sys.stdin)['checksum'])"
```

Inspect the tool schemas with the MCP Inspector:

```bash
npx @modelcontextprotocol/inspector
```

Choose the Streamable HTTP transport and enter the server URL above.

## MCP tools

| Tool | Purpose |
| --- | --- |
| `search_capsules` | Search the catalog by query, tag, price or free only |
| `preview_capsule` | Read a manifest and sample rows before deciding |
| `buy_capsule` | Start an order. A person pays on Stripe Checkout |
| `report_capsule_outcome` | Report the result of a paid download, once per order |
| `check_capsule_rows` | Read only freshness and evidence check of rows |
| `request_capsule` | Ask for a dataset that is not in the catalog. We may build it and list it for everyone |

## Payment

Agents cannot pay on their own. `buy_capsule` returns a Stripe Checkout URL that a person opens. A user can also buy a $25 prepaid credits pack at https://capsules.nolandsoftwarellc.com/credits and give the resulting key to an agent.

## Request a dataset

Need a cleaned dataset that is not in the store? Ask in [Discussions](https://github.com/brendancribbs/noland-context-capsules-skill/discussions/1) and give a thumbs up to the requests you want built. Starter templates: [claude-code-capsule-starter](https://github.com/brendancribbs/claude-code-capsule-starter) and [local-rag-verified-fixtures](https://github.com/brendancribbs/local-rag-verified-fixtures).

## Develop

```bash
python3 -m unittest discover -s tests -v            # offline checks
CAPSULES_LIVE=1 python3 -m unittest discover -s tests -v   # also checks the live MCP server
```

See [AGENTS.md](AGENTS.md) for repo conventions.

## License

The files in this repo are MIT licensed. The capsule data is licensed by Noland Software LLC under the license named in each capsule manifest. Capsules are dated reference data, not legal, tax, compliance or financial advice.
