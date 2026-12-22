import pathlib
import re
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
WF_PATH = REPO_ROOT / ".github" / "workflows" / "metarang-core.yml"


class TestMetarangCoreWorkflowInvariants(unittest.TestCase):
    def test_workflow_secret_syntax_queue_and_arbitration(self):
        self.assertTrue(WF_PATH.is_file(), f"Missing {WF_PATH}")
        raw = WF_PATH.read_bytes()
        self.assertNotIn(b"\r\n", raw, "CRLF line endings forbidden in workflow YAML")
        text = raw.decode("utf-8")
        self.assertIsNone(re.search(r"(?<!\{)\$\{\s*secrets\.", text))
        self.assertNotIn("secrets: inherit", text)
        self.assertIn("needs: [governance, security-gate]", text)
        self.assertIn("reusable-arbitration-gate.yml@v2", text)
        self.assertIn("reusable-security-gate.yml@v2", text)
        self.assertIn("types: [opened, reopened]", text)
        self.assertEqual(text.count("${{ secrets.GEMINI_API_KEY }}"), 2)

    def test_auto_sync_workflow_app_token_and_pr_fallback(self):
        sync_wf = REPO_ROOT / ".github" / "workflows" / "auto-sync-algorithms.yml"
        self.assertTrue(sync_wf.is_file(), f"Missing {sync_wf}")
        raw = sync_wf.read_bytes()
        self.assertNotIn(b"\r\n", raw, "CRLF line endings forbidden in auto-sync-algorithms.yml")
        text = raw.decode("utf-8")
        self.assertIn("pull-requests: write", text)
        self.assertIn(
            "actions/create-github-app-token@f418cff399f7aef4c2f0ad47e25ca7a6abbdd6fc",
            text,
        )
        self.assertIn("chore/auto-sync-algorithms-", text)
        self.assertIn("gh pr create", text)
        self.assertNotRegex(text, r"if:.*secrets\.")
        self.assertNotIn("secrets: inherit", text)


if __name__ == "__main__":
    unittest.main()

