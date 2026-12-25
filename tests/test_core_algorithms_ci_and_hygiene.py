import json
import pathlib
import re
import subprocess
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import extract_org_algorithms as eoa  # noqa: E402

CANONICAL_THIRD_PARTY_REFS = frozenset({
    "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1",
    "actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0",
    "actions/create-github-app-token@acaece7d8da19e4b5d04e168913c70a76932682e",
})


def _extract_run_blocks(yaml_text: str) -> list[str]:
    blocks: list[str] = []
    lines = yaml_text.splitlines()
    idx = 0
    while idx < len(lines):
        m = re.match(r"^(\s*)(?:-\s*)?run:\s*(.*)$", lines[idx])
        if not m:
            idx += 1
            continue
        base_indent = len(m.group(1))
        inline = m.group(2).strip()
        if inline and not inline.startswith(("|", ">")):
            blocks.append(inline)
            idx += 1
            continue
        chunk: list[str] = []
        idx += 1
        while idx < len(lines):
            raw = lines[idx]
            if raw.strip() and (len(raw) - len(raw.lstrip(" "))) <= base_indent:
                break
            chunk.append(raw)
            idx += 1
        blocks.append("\n".join(chunk))
    return blocks


class TestCoreAlgorithmsCiAndHygiene(unittest.TestCase):
    def test_workflows_root_permissions_sha_pins_and_no_run_injection(self):
        req_path = REPO_ROOT / "requirements.txt"
        self.assertTrue(req_path.is_file(), "requirements.txt required for auto-ci / ci-python")
        self.assertNotIn(b"\r\n", req_path.read_bytes())
        self.assertRegex(req_path.read_text(encoding="utf-8"), r"(?m)^pytest==\d+\.\d+\.\d+\s*$")

        for wf_name in ("metarang-core.yml", "auto-sync-algorithms.yml"):
            wf_path = REPO_ROOT / ".github" / "workflows" / wf_name
            self.assertTrue(wf_path.is_file(), f"Missing workflow {wf_name}")
            raw = wf_path.read_bytes()
            self.assertNotIn(b"\r\n", raw, f"CRLF forbidden in {wf_name}")
            text = raw.decode("utf-8")
            self.assertNotIn("secrets: inherit", text)
            self.assertRegex(text, r"(?m)^permissions:\s*\{\}\s*$")
            self.assertRegex(text, r"(?m)^concurrency:\s*$")
            self.assertLess(text.index("permissions: {}"), text.index("\njobs:\n"))
            for block in _extract_run_blocks(text):
                self.assertNotIn("${{", block, f"Raw expression injection inside run: in {wf_name}")
            for m in re.finditer(r"(?m)^\s*-?\s*uses:\s*([^@\s]+)@([^\s#]+)", text):
                action, ref = m.group(1), m.group(2)
                if action.startswith("WORLD-OF-METARANG/ci-actions/"):
                    self.assertEqual(ref, "v2")
                else:
                    self.assertRegex(ref, r"^[0-9a-f]{40}$")
                    self.assertIn(f"{action}@{ref}", CANONICAL_THIRD_PARTY_REFS)

        core_text = (REPO_ROOT / ".github" / "workflows" / "metarang-core.yml").read_text(encoding="utf-8")
        self.assertIn("GEMINI_API_KEY_POOL: ${{ secrets.GEMINI_API_KEY_POOL }}", core_text)
        self.assertIn("needs: [governance, security-gate]", core_text)

        sync_text = (REPO_ROOT / ".github" / "workflows" / "auto-sync-algorithms.yml").read_text(encoding="utf-8")
        for needle in ("[skip-doc-sync]", "[skip ci]", "GH006", "chore/auto-sync-algorithms-", "requirements.txt"):
            self.assertIn(needle, sync_text)

    def test_sec_ca_04_canonical_agpl_license_and_gitattributes(self):
        lic_path = REPO_ROOT / "LICENSE"
        self.assertTrue(lic_path.is_file(), "Missing constitutional GNU AGPL-3.0 LICENSE (SEC-CA-04)")
        lic_raw = lic_path.read_bytes()
        self.assertNotIn(b"\r\n", lic_raw)
        self.assertGreaterEqual(len(lic_raw), 34000)
        lic_text = lic_raw.decode("utf-8")
        self.assertIn("GNU AFFERO GENERAL PUBLIC LICENSE", lic_text)
        self.assertIn("Version 3, 19 November 2007", lic_text)
        attr_path = REPO_ROOT / ".gitattributes"
        self.assertTrue(attr_path.is_file())
        self.assertNotIn(b"\r\n", attr_path.read_bytes())
        self.assertIn("* text=auto eol=lf", attr_path.read_text(encoding="utf-8"))

    def test_sec_ca_05_no_scratch_probes_or_tracked_bytecode(self):
        self.assertEqual(list(REPO_ROOT.glob("E2E_HEALTHCHECK*")), [])
        gi_text = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
        for pattern in ("__pycache__/", "*.py[cod]", ".pytest_cache/", ".venv/", ".env*", ".DS_Store", "E2E_HEALTHCHECK*"):
            self.assertIn(pattern, gi_text)
        tracked = subprocess.check_output(["git", "ls-files"], cwd=str(REPO_ROOT), text=True).splitlines()
        self.assertFalse(any(p.endswith(".pyc") or "__pycache__/" in p for p in tracked))
        self.assertFalse(any(pathlib.Path(p).name.startswith("E2E_HEALTHCHECK") for p in tracked))

    def test_control_plane_dna_agents_and_alg_ai_10_registry_invariants(self):
        dna_path = REPO_ROOT / "metarang.dna.json"
        self.assertTrue(dna_path.is_file())
        self.assertNotIn(b"\r\n", dna_path.read_bytes())
        dna = json.loads(dna_path.read_text(encoding="utf-8"))
        self.assertEqual(dna.get("dna_schema_version"), "2.1.0")
        self.assertEqual(dna.get("organization"), "WORLD-OF-METARANG")
        self.assertEqual(dna.get("repo_slug"), "core-algorithms")
        self.assertEqual(dna.get("science_branch"), "algorithmic-specifications")
        self.assertEqual(dna.get("deployment_plane"), "AI-Governance-Specs")
        self.assertEqual(dna.get("criticality_tier"), "Tier-1-Mission-Critical")
        self.assertTrue(dna.get("atomic_lock_peers"))
        self.assertTrue(dna.get("mandatory_verification_commands"))

        agents_text = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("## 0. Autonomous Preflight Bootloader", agents_text)
        self.assertIn("metarang_preflight.py --repos core-algorithms", agents_text)
        self.assertIn("metarang_get_live_governance_context", agents_text)
        self.assertIn("governance-constitution.json", agents_text)
        self.assertIn("v2.9.0", agents_text)
        self.assertTrue((REPO_ROOT / "GEMINI.md").is_file())

        reg = json.loads((REPO_ROOT / "catalog" / "algorithms-registry.json").read_text(encoding="utf-8"))
        algos = reg.get("algorithms", [])
        self.assertGreaterEqual(len(algos), 65)
        alg_ai_10 = next((a for a in algos if a.get("algo_id") == "ALG-AI-10"), None)
        self.assertIsNotNone(alg_ai_10, "ALG-AI-10 must remain registered")
        self.assertTrue(alg_ai_10["invariant_locked"])
        self.assertEqual(alg_ai_10["file_path"], "scripts/extract_org_algorithms.py")
        local_only = {"algorithms": [a for a in algos if a.get("source_repo") == "core-algorithms"]}
        self.assertEqual(eoa.verify_registry_live(local_only, REPO_ROOT.parent), [])


if __name__ == "__main__":
    unittest.main()
