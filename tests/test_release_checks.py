import importlib.util
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
MODULE = importlib.util.spec_from_file_location("check_release", ROOT / "tools/check_release.py")
checker = importlib.util.module_from_spec(MODULE)
MODULE.loader.exec_module(checker)


class ReleaseChecks(unittest.TestCase):
    def test_candidate_passes(self):
        result = checker.check(ROOT)
        self.assertEqual(result["issues"], [])
        self.assertEqual(result["expert_routes"], 16)
        self.assertEqual(result["diagnostic_designs"], 14)

    def test_changed_payload_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "candidate"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            with (root / "README.md").open("a") as handle:
                handle.write("\nEdited after manifest generation.\n")
            rules = {issue["rule"] for issue in checker.check(root)["issues"]}
            self.assertIn("manifest_hash_mismatch", rules)

    def test_escape_and_missing_link(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            results = checker.check_links(root, root / "README.md", "[x](../outside.md) [y](absent.md)")
            self.assertEqual([x["rule"] for x in results], ["escaping_link", "missing_link"])

    def test_secret_detection_reports_rule_only(self):
        sample = "ghp_" + "z" * 30
        self.assertEqual(checker.scan_text("synthetic", sample), [
            {"file": "synthetic", "line": 1, "rule": "github_token"}
        ])


if __name__ == "__main__":
    unittest.main()
