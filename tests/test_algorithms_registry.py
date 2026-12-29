import copy
import json
import pathlib
import re
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import extract_org_algorithms as eoa  # noqa: E402

SCHEMA_PATH = REPO_ROOT / "schema" / "algorithm-entry.schema.json"
REGISTRY_PATH = REPO_ROOT / "catalog" / "algorithms-registry.json"
SYNC_WF_PATH = REPO_ROOT / ".github" / "workflows" / "auto-sync-algorithms.yml"
GEMINI_PATH = REPO_ROOT / "GEMINI.md"

EXPECTED_CATEGORIES = [
    "consensus-and-dao",
    "tokenomics-and-defi",
    "meritocracy-and-xp",
    "compilers-iot-and-parallelism",
    "spatial-3d-and-gis",
    "security-crypto-and-networking",
    "ai-graph-and-observability",
    "sheet-cellular-governance",
]


class TestCoreAlgorithmsRegistry(unittest.TestCase):
    def test_registry_schema_categories_and_dossiers(self):
        self.assertTrue(SCHEMA_PATH.is_file())
        self.assertTrue(REGISTRY_PATH.is_file())
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))

        algos = registry.get("algorithms", [])
        self.assertGreaterEqual(len(algos), 50, "Expected deep multi-repo algorithm catalog")

        seen_ids = set()
        for entry in algos:
            errs = eoa.validate_entry(entry, schema)
            self.assertEqual(errs, [], f"Validation errors: {errs}")
            self.assertNotIn(entry["algo_id"], seen_ids)
            seen_ids.add(entry["algo_id"])

        for cat in EXPECTED_CATEGORIES:
            dossier = REPO_ROOT / "catalog" / cat / "README.md"
            self.assertTrue(dossier.is_file(), f"Missing dossier for {cat}")
            self.assertNotIn(b"\r\n", dossier.read_bytes())
            self.assertGreater(registry["summary"]["by_category"].get(cat, 0), 0)

        self.assertEqual(
            registry["summary"]["total_covered_repositories"],
            registry["summary"]["total_active_repositories"],
            "All active repositories must be represented in algorithms-registry.json",
        )

    def test_incremental_single_repo_sync_detects_drift_and_new_algo(self):
        registry = copy.deepcopy(json.loads(REGISTRY_PATH.read_text(encoding="utf-8")))
        sample = next(e for e in registry["algorithms"] if e["source_repo"] == "dao-governance")
        old_fp = sample["sha256_ast_fingerprint"]

        fake_files = {
            ("dao-governance", sample["file_path"]): (
                "// updated vote logic\n"
                "export function computeProgressiveVoteImpact(rawAmount: number, burnedAmount: number, decayDivisor: number) {\n"
                "  return Math.max(0, (rawAmount - burnedAmount) / (decayDivisor + 1));\n"
                "}\n"
            ),
            ("dao-governance", "workers/quorum_scoring.ts"): (
                "export function quorum_scoring(votes: number[]): number {\n"
                "  return votes.reduce((a, b) => a + b, 0);\n"
                "}\n"
            ),
        }

        updated, events = eoa.sync_single_repo_entries(
            registry,
            "dao-governance",
            lambda r, p: fake_files.get((r, p)),
            changed_files=[sample["file_path"], "workers/quorum_scoring.ts"],
            verified_at="2026-12-21T15:00:00Z",
        )
        actions = {ev["action"] for ev in events}
        self.assertIn("updated", actions)
        self.assertIn("registered", actions)
        refreshed = next(e for e in updated["algorithms"] if e["algo_id"] == sample["algo_id"])
        self.assertNotEqual(refreshed["sha256_ast_fingerprint"], old_fp)

    def test_auto_sync_workflow_invariants_and_sha_pinning(self):
        self.assertTrue(SYNC_WF_PATH.is_file())
        raw = SYNC_WF_PATH.read_bytes()
        self.assertNotIn(b"\r\n", raw)
        text = raw.decode("utf-8")
        self.assertIn("algorithm-registry-sync", text)
        self.assertIn("[skip-doc-sync]", text)
        self.assertNotIn("secrets: inherit", text)
        for line in text.splitlines():
            m = re.search(r"uses:\s*([^@\s]+)@([^\s#]+)", line)
            if m:
                ref = m.group(2)
                self.assertRegex(ref, r"^[0-9a-f]{40}$", f"Unpinned action ref: {line}")

    def test_extractor_has_no_hardcoded_repo_count_and_bootloader_present(self):
        extractor_text = (REPO_ROOT / "scripts" / "extract_org_algorithms.py").read_text(encoding="utf-8")
        self.assertIn("repo-registry.json", extractor_text)
        gemini_text = GEMINI_PATH.read_text(encoding="utf-8")
        self.assertIn("Autonomous Preflight Bootloader", gemini_text)
        self.assertIn("metarang_preflight.py", gemini_text)
        self.assertIn("metarang_get_live_governance_context", gemini_text)

    def test_verify_registry_live_detects_missing_file_symbol_and_ast_drift(self):
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            org = pathlib.Path(tmp)
            src_file = org / "demo-repo" / "src" / "calc.py"
            src_file.parent.mkdir(parents=True, exist_ok=True)
            src_file.write_text(
                "def alpha(x):\n"
                "    return x + 1\n"
                "\n"
                "def compute_score(a, b):\n"
                "    return (a * 2) + b\n",
                encoding="utf-8",
            )
            start_line, end_line, sym = eoa.locate_symbol_span(src_file.read_text(encoding="utf-8"), "compute_score")
            slice_text = "\n".join(src_file.read_text(encoding="utf-8").splitlines()[start_line - 1 : end_line])
            fp = eoa.compute_ast_fingerprint(slice_text)

            base_reg = {
                "algorithms": [
                    {
                        "algo_id": "ALG-TEST-01",
                        "source_repo": "demo-repo",
                        "file_path": "src/calc.py",
                        "symbol_name": sym,
                        "start_line": start_line,
                        "end_line": end_line,
                        "sha256_ast_fingerprint": fp,
                    }
                ]
            }
            # 1. Exact live parity passes
            self.assertEqual(eoa.verify_registry_live(base_reg, org), [])

            # 2. Missing file fails
            missing_reg = copy.deepcopy(base_reg)
            missing_reg["algorithms"][0]["file_path"] = "src/does_not_exist.py"
            errs_missing = eoa.verify_registry_live(missing_reg, org)
            self.assertTrue(any("live source missing" in e for e in errs_missing))

            # 3. Shifted/wrong symbol fails
            bad_sym_reg = copy.deepcopy(base_reg)
            bad_sym_reg["algorithms"][0]["symbol_name"] = "nonexistent_symbol"
            errs_sym = eoa.verify_registry_live(bad_sym_reg, org)
            self.assertTrue(any("not found inside" in e for e in errs_sym))

            # 4. Modified AST fingerprint fails
            src_file.write_text(
                "def alpha(x):\n"
                "    return x + 1\n"
                "\n"
                "def compute_score(a, b):\n"
                "    return (a * 3) + b\n",
                encoding="utf-8",
            )
            errs_fp = eoa.verify_registry_live(base_reg, org)
            self.assertTrue(any("AST SHA-256 drift" in e for e in errs_fp))


if __name__ == "__main__":
    unittest.main()
