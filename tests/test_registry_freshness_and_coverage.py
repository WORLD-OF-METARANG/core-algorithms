import json
import pathlib
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import cellular_usage_enricher as cue  # noqa: E402
import registry_hygiene as rh  # noqa: E402

ALLTIME_ALGOS = ("ALG-SH-46", "ALG-SH-47", "ALG-SH-48", "ALG-SH-49", "ALG-SH-50", "ALG-SH-51", "ALG-SH-52")
TABS7_17_ALGOS = ("ALG-SH-32", "ALG-SH-33", "ALG-SH-34", "ALG-SH-35", "ALG-SH-36", "ALG-SH-37", "ALG-SH-38", "ALG-SH-39", "ALG-SH-40", "ALG-SH-41", "ALG-SH-42", "ALG-SH-43", "ALG-SH-44", "ALG-SH-45")
SPACE_PATH_ALGOS = ("ALG-TOK-05", "ALG-GIS-05", "ALG-GIS-06", "ALG-GIS-07")
EXTENDED_VERIFIED_ALGOS = (
    "ALG-TOK-03", "ALG-TOK-05", "ALG-TOK-09", "ALG-TOK-10",
    "ALG-XP-08", "ALG-MFL-07", "ALG-MFL-09",
    "ALG-GIS-01", "ALG-GIS-02", "ALG-GIS-03", "ALG-GIS-04", "ALG-GIS-09",
    "ALG-SEC-08", "ALG-SEC-09", "ALG-SEC-11", "ALG-AI-08",
)


class TestRegistryFreshnessPermalinksAndFullCoverage(unittest.TestCase):
    """Covers all 117 cataloged algorithms (65 code/hybrid + 52 ALG-SH-* cellular formulas: ALG-SH-01..ALG-SH-52)."""

    def setUp(self):
        self.reg = json.loads((REPO_ROOT / "catalog" / "algorithms-registry.json").read_text(encoding="utf-8"))
        self.by_id = {e["algo_id"]: e for e in self.reg["algorithms"]}

    def test_fresh_timestamps_stage1_planes_and_87_of_87_full_coverage(self):
        self.assertGreater(self.reg["generated_at_utc"], "2026-12-22T21:35:10Z")
        self.assertEqual(self.reg["summary"]["total_algorithms"], 117)
        self.assertEqual(self.reg["summary"]["invariant_locked_count"], 45)
        self.assertEqual(self.reg["summary"]["covered_test_count"], 117)
        self.assertEqual(self.reg["summary"]["partial_test_count"], 0)
        self.assertEqual(self.reg["summary"]["uncovered_test_count"], 0)
        self.assertEqual(self.reg["summary"]["uncovered_algo_ids"], [])
        self.assertEqual(
            self.reg["summary"]["by_execution_plane"],
            {"CODE_AST": 63, "SHEET_CELL_FORMULA": 52, "HYBRID_DUAL_LOCKED": 2},
        )
        for i in range(1, 53):
            aid = f"ALG-SH-{i:02d}"
            self.assertIn(aid, self.by_id)
            sh = self.by_id[aid]
            self.assertEqual(sh["execution_plane"], "SHEET_CELL_FORMULA")
            self.assertIn("!", sh["live_formulatext_ref"])
            self.assertTrue(sh["canonical_formula"].startswith("="))
            self.assertEqual(sh["canonical_formula"].count("("), sh["canonical_formula"].count(")"), aid)
            self.assertEqual(sh["canonical_formula"].count('"') % 2, 0, aid)
            self.assertEqual(sh["sha256_fingerprint"], cue.compute_formula_fingerprint(sh["canonical_formula"]))
        self.assertEqual(self.by_id["ALG-MFL-06"]["execution_plane"], "HYBRID_DUAL_LOCKED")
        self.assertEqual(self.by_id["ALG-MFL-06"]["live_formulatext_ref"], "Remediation_Waves!C3")
        self.assertEqual(self.by_id["ALG-XP-04"]["execution_plane"], "HYBRID_DUAL_LOCKED")
        self.assertEqual(self.by_id["ALG-XP-04"]["live_formulatext_ref"], "Contributors_Master!Q3")
        for entry in self.reg["algorithms"]:
            self.assertGreater(entry["verified_at_utc"], "2026-12-22T21:35:10Z")
            self.assertEqual(entry["test_coverage_status"], "covered", entry["algo_id"])
            self.assertTrue(entry.get("test_files"), f"Missing test_files for {entry['algo_id']}")
            self.assertIn("->", entry["composition_dag"])
            self.assertGreater(entry["active_instances_count"], 0, entry["algo_id"])
            self.assertGreater(entry["daily_exec_estimate"], 0, entry["algo_id"])

    def test_rfc3986_space_path_permalink_canonicalization(self):
        for aid in SPACE_PATH_ALGOS:
            entry = self.by_id[aid]
            self.assertIn("%20", entry["permalink"])
            self.assertNotIn("%2520", entry["permalink"])
            self.assertNotIn(" ", entry["permalink"])
            self.assertEqual(rh.validate_permalink_parity(entry), [])
        idem = rh.canonicalize_rfc3986_permalink(
            "WORLD-OF-METARANG", "contracts-sovereign-assets", "Ariyana%20tower/AriyanaTower.sol", 58, 93
        )
        self.assertEqual(idem, self.by_id["ALG-TOK-05"]["permalink"])

    def test_invariants_for_vesting_contracts_gis_security_and_topology(self):
        self.assertEqual(rh.linear_vesting_releasable(1_000, 100, 50, 200, 140, 0), 0)
        mid = rh.linear_vesting_releasable(1_000, 100, 50, 200, 200, 100)
        end = rh.linear_vesting_releasable(1_000, 100, 50, 200, 400, 100)
        self.assertEqual((mid, end), (400, 900))
        d1 = rh.deterministic_edge_digest("shared-contracts", "shared-sdk", "LOCKSTEP")
        self.assertEqual(len(d1), 64)
        self.assertEqual(d1, rh.deterministic_edge_digest("shared-contracts", "shared-sdk", "LOCKSTEP"))
        for aid in EXTENDED_VERIFIED_ALGOS:
            entry = self.by_id[aid]
            self.assertGreaterEqual(len(entry["invariants"]), 1)
            self.assertEqual(len(entry["sha256_ast_fingerprint"]), 64)
            self.assertEqual(rh.validate_permalink_parity(entry), [])


    def test_alltime_history_algorithms_registered_and_dual_scoped(self):
        refs = {"ALG-SH-46": "Dashboard_Summary!B40", "ALG-SH-47": "Dashboard_Summary!B41", "ALG-SH-48": "Dashboard_Summary!B42", "ALG-SH-49": "Dashboard_Summary!B43", "ALG-SH-50": "Dashboard_Summary!B44", "ALG-SH-51": "Dashboard_Summary!H88", "ALG-SH-52": "Contributors_Master!J3"}
        for aid in ALLTIME_ALGOS:
            e = self.by_id[aid]
            self.assertEqual(e["live_formulatext_ref"], refs[aid])
            self.assertEqual(e["source_repo"], "task-hub")
            self.assertEqual(e["file_path"], "scripts/sheets_compiler/alltime_history_formulas.py")
            self.assertFalse(e["invariant_locked"])
        self.assertIn("Historical_Tasks_Catalog!B2", self.by_id["ALG-SH-46"]["canonical_formula"])
        self.assertIn("COUNTUNIQUE", self.by_id["ALG-SH-47"]["canonical_formula"])
        self.assertIn("Historical_Tasks_Catalog!C$3:C$2500", self.by_id["ALG-SH-51"]["canonical_formula"])
        self.assertIn("AllTimeTasks=", self.by_id["ALG-SH-52"]["canonical_formula"])
        self.assertIn("HistTasks=", self.by_id["ALG-SH-31"]["canonical_formula"])
        self.assertEqual(self.by_id["ALG-SH-03"]["live_formulatext_ref"], "Dashboard_Summary!E46")

if __name__ == "__main__":
    unittest.main()
