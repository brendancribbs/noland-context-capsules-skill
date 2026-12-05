# Noland Context Capsules

This extension connects Gemini CLI to the Noland Context Capsules MCP server (`https://capsules.nolandsoftwarellc.com/mcp`) and bundles an agent skill.

Use the MCP tools `search_capsules`, `preview_capsule`, `buy_capsule`, `report_capsule_outcome` and `check_capsule_rows` when a task needs dated, sourced reference data such as LLM and cloud GPU pricing.

Rules:
- Start with `search_capsules` using `free_only: true` to find free samples.
- Verify the SHA-256 of any downloaded zip against `checksum_sha256` in the manifest.
- Cite `source_url` and `verified_at` for each fact, and respect `valid_until`.
- Never pay for a capsule yourself. Show the `checkout_url` from `buy_capsule` to the user.

The full workflow is in `skills/noland-context-capsules/SKILL.md`.
