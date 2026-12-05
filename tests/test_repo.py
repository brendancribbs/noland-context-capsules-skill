"""Checks that the skill and manifests are valid and match the live server."""
import json
import os
import re
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "noland-context-capsules" / "SKILL.md"
BASE = "https://capsules.nolandsoftwarellc.com"
LIVE = os.environ.get("CAPSULES_LIVE") == "1"


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    fields = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def post_mcp(payload):
    request = urllib.request.Request(
        BASE + "/mcp",
        data=json.dumps(payload).encode(),
        headers={"content-type": "application/json", "accept": "application/json, text/event-stream"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


class OfflineTests(unittest.TestCase):
    def test_skill_frontmatter(self):
        fields = frontmatter(SKILL.read_text())
        self.assertEqual(fields.get("name"), "noland-context-capsules")
        self.assertGreater(len(fields.get("description", "")), 40)

    def test_skill_folder_matches_name(self):
        self.assertEqual(SKILL.parent.name, frontmatter(SKILL.read_text())["name"])

    def test_gemini_manifest(self):
        manifest = json.loads((ROOT / "gemini-extension.json").read_text())
        self.assertEqual(manifest["name"], "noland-context-capsules")
        self.assertTrue(re.fullmatch(r"[a-z0-9-]+", manifest["name"]))
        self.assertEqual(manifest["mcpServers"]["noland-context-capsules"]["httpUrl"], BASE + "/mcp")
        self.assertTrue((ROOT / manifest["contextFileName"]).exists())

    def test_no_secrets(self):
        for path in ROOT.rglob("*"):
            if path.is_file() and ".git" not in path.parts and path.suffix in {".md", ".json", ".py", ".yml"}:
                self.assertIsNone(re.search(r"ncc_live_[a-f0-9]{64}", path.read_text()), path)


@unittest.skipUnless(LIVE, "set CAPSULES_LIVE=1 to check the live server")
class LiveTests(unittest.TestCase):
    def test_tools_documented(self):
        tools = post_mcp({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})["result"]["tools"]
        text = SKILL.read_text() + (ROOT / "README.md").read_text()
        for tool in tools:
            self.assertIn("`%s`" % tool["name"], text)

    def test_endpoints_exist(self):
        with urllib.request.urlopen(BASE + "/openapi.json", timeout=30) as response:
            paths = json.load(response)["paths"]
        for path in ["/v1/search", "/v1/capsules/{id}", "/v1/capsules/{id}/sample", "/v1/orders",
                     "/v1/orders/{id}", "/v1/orders/{id}/download", "/v1/capsules/{id}/check"]:
            self.assertIn(path, paths)

    def test_free_flagship_listed(self):
        result = post_mcp({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                           "params": {"name": "search_capsules", "arguments": {"free_only": True}}})
        ids = [c["id"] for c in json.loads(result["result"]["content"][0]["text"])["capsules"]]
        self.assertIn("live-llm-cloud-gpu-pricing-matrix", ids)


if __name__ == "__main__":
    unittest.main()
