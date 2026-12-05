# Install guide for Cline and other agents

Noland Context Capsules is a hosted MCP server. Nothing is installed locally and no API key is needed.

1. Add this server to your MCP settings:

```json
{
  "mcpServers": {
    "noland-context-capsules": {
      "url": "https://capsules.nolandsoftwarellc.com/mcp",
      "type": "streamableHttp",
      "disabled": false
    }
  }
}
```

2. Verify by calling the tool `search_capsules` with `{"free_only": true}`. You should get a list of free capsules with `sample_url` links.

3. Read `skills/noland-context-capsules/SKILL.md` for the workflow: preview, download a free sample, verify the SHA-256, cite sources.

Never pay for a capsule yourself. Show the `checkout_url` from `buy_capsule` to the user.
