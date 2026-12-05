# AGENTS.md

This repo has no application code. It ships an agent skill, a Gemini CLI extension manifest and docs for Noland Context Capsules.

## Layout
- `skills/noland-context-capsules/SKILL.md`: the skill. Frontmatter needs `name` and `description`.
- `gemini-extension.json` and `GEMINI.md`: Gemini CLI extension. The manifest stays in the repo root.
- `.mcp.json`: project scoped MCP config (Claude Code, and auto detected by cursor.directory).
- `README.md`, `llms-install.md`: install docs for each client.
- `tests/`: standard library unit tests. Offline by default; `CAPSULES_LIVE=1` adds live checks.
- `.github/workflows/ci.yml`: runs the tests on every push and pull request.

## Rules
- Never invent features. Tool names and endpoints must match the live `tools/list` and `/openapi.json`. The live tests enforce this.
- Keep files under 300 lines. Keep one skill per folder.
- No secrets, tokens or API keys in this repo. Examples use placeholders only.
- Never tell an agent to pay on its own. Payment is always completed by a person.
- Keep `version` in `gemini-extension.json` in sync with the release tag.
- Add or update a test with every change to the skill or manifests.
