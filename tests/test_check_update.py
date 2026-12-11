"""Release-channel and quota regressions. These tests make no network requests."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from threading import Event
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "bin/check-update.py"
spec = importlib.util.spec_from_file_location("infra_check_update", SCRIPT)
scanner = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = scanner
spec.loader.exec_module(scanner)


def release(tag, **flags):
    return dict(tagName=tag, url="https://example.org/" + tag, publishedAt="2026-01-01",
                **({"isDraft": False, "isPrerelease": False} | flags))


class CheckUpdateTests(unittest.TestCase):
    def test_gateway_release_channels(self):
        check = scanner.Check("magpie-cli", "0.1.5500", scanner.OFFICIAL["magpie-cli"])
        feed = dict(version="0.1.5560", url="https://github.com/yetone/magpie-releases/releases/tag/v0.1.5560")
        result = scanner.catalog(check, json.dumps(feed).encode())
        self.assertEqual((result["tag"], result["url"]), ("v0.1.5560", feed["url"]))
        self.assertEqual(scanner.tag_version("transports/v2.9.0", "bifrost-http"), "2.9.0")
        self.assertIsNone(scanner.tag_version("ent-v2.9.0-base", "bifrost-http"))

    def test_vscode_historical_labels(self):
        feed = ["1.99.9", "1.100.0", "0.10.6-release", "0.10.1-preview"]
        result = scanner.catalog(scanner.Check("code", "1.99.9", "vendor"), json.dumps(feed).encode())
        self.assertEqual(result["latest"], "1.100.0")

    def test_wireguard_release_tags(self):
        tags = b"<a>v1.0.20260223</a><a>v1.0.20270101-rc1</a><a>v1.0.20250521</a>"
        result = scanner.catalog(scanner.Check("wg", "1.0.20250521", "vendor"), tags)
        self.assertEqual((result["tag"], result["latest"]), ("v1.0.20260223", "1.0.20260223"))

    def test_release_channels_and_unpublished_tag(self):
        project = {"latestRelease": release("v1.9.0"),
                   "releases": {"nodes": [release("v2.1.0"), release("v1.10.0"),
                                          release("v1.11.0", isPrerelease=True), release("v1.12.0", isDraft=True)]},
                   "refs": {"nodes": [{"name": "v1.13.0"}]}}
        result = scanner.published(scanner.Check("opencode", "1.9.0", "owner/repo"), project)
        self.assertEqual((result["tag"], result["other_channel_tag"], result["tag_hint"]),
                         ("v1.10.0", "v2.1.0", "v1.13.0"))
        self.assertIsNone(scanner.tag_version("v9.0.0", "codex"))
        self.assertLess(scanner.version_key("1.37.2+k3s2"), scanner.version_key("1.37.2+k3s10"))
        self.assertEqual(scanner.tag_version("RELEASE.2026-11-12T00-00-00Z", "mcli"), "20261112000000.0.0")

    def test_one_batch_preserves_partial_results(self):
        repo = {"latestRelease": release("v1.0.0"), "releases": {"nodes": []}, "refs": {"nodes": []}}
        reply = {"data": {"r0": None, "r1": repo, "rateLimit": {"cost": 1, "remaining": 42}},
                 "errors": [{"path": ["r0"], "message": "missing repository"}]}
        with patch.object(scanner.subprocess, "run", return_value=subprocess.CompletedProcess(
                [], 1, json.dumps(reply), "")) as api:
            results, quota = scanner.github(["test/first", "test/second"], {}, Event())
        api.assert_called_once()
        query = json.loads(api.call_args.kwargs["input"])["query"]
        self.assertEqual(query.count(":repository("), 2)
        self.assertEqual(results["test/first"]["error"], "missing repository")
        self.assertEqual(results["test/second"], repo)
        self.assertEqual(quota["cost"], 1)

    def test_rate_limit_stops_further_calls(self):
        reply = {"errors": [{"message": "API rate limit exceeded"}]}
        with patch.object(scanner.subprocess, "run", return_value=subprocess.CompletedProcess(
                [], 1, json.dumps(reply), "")) as api:
            limited = Event()
            scanner.github(["test/first"], {}, limited)
            result, quota = scanner.github(["test/second"], {}, limited)
        api.assert_called_once()
        self.assertTrue(limited.is_set())
        self.assertIn("error", result["test/second"])
        self.assertIsNone(quota)


if __name__ == "__main__":
    unittest.main()
