# Install guide for Cline and other agents

Noland Context Capsules is a hosted MCP server. Nothing is installed locally and no API key is needed.

## Cline CLI

```bash
cline mcp add noland-context-capsules --transport streamable-http https://capsules.nolandsoftwarellc.com/mcp --yes
```

This writes `~/.cline/data/settings/cline_mcp_settings.json`. To confirm:

```bash
cline config mcp
```

You should see `noland-context-capsules [streamableHttp]`.

## Manual config

Add this block to `cline_mcp_settings.json` (CLI path above, or the MCP settings JSON in the Cline editor extension):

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

No headers and no auth are required for search and preview.

## Verify

Call the tool `search_capsules` with `{"free_only": true}`. You should get a list of free capsules with `sample_url` links, including `live-llm-cloud-gpu-pricing-matrix` when that promo is still active.

Read `skills/noland-context-capsules/SKILL.md` for the workflow: preview, download a free sample, verify the SHA-256, cite sources.

Never pay for a capsule yourself. Show the `checkout_url` from `buy_capsule` to the user.
