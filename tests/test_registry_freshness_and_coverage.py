import json
import pathlib
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import registry_hygiene as rh

SPACE_PATH_ALGOS = ("ALG-TOK-05", "ALG-GIS-05", "ALG-GIS-06", "ALG-GIS-07")
EXTENDED_VERIFIED_ALGOS = (
    "ALG-TOK-03", "ALG-TOK-05", "ALG-TOK-09", "ALG-TOK-10",
    "ALG-XP-08", "ALG-MFL-07", "ALG-MFL-09",
    "ALG-GIS-01", "ALG-GIS-02", "ALG-GIS-03", "ALG-GIS-04", "ALG-GIS-09",
    "ALG-SEC-08", "ALG-SEC-09", "ALG-SEC-11", "ALG-AI-08",
)


class TestRegistryFreshnessPermalinksAndFullCoverage(unittest.TestCase):
    """Covers BUG-CA-REGISTRY-FRESHNESS-COV-01 across all 65 cataloged algorithms."""

    def setUp(self):
        self.reg = json.loads((REPO_ROOT / "catalog" / "algorithms-registry.json").read_text(encoding="utf-8"))
        self.by_id = {e["algo_id"]: e for e in self.reg["algorithms"]}

    def test_fresh_timestamps_and_65_of_65_full_coverage(self):
        self.assertGreater(self.reg["generated_at_utc"], "2026-12-22T21:35:10Z")
        self.assertEqual(self.reg["summary"]["total_algorithms"], 65)
        self.assertEqual(self.reg["summary"]["invariant_locked_count"], 45)
        self.assertEqual(self.reg["summary"]["covered_test_count"], 65)
        self.assertEqual(self.reg["summary"]["partial_test_count"], 0)
        self.assertEqual(self.reg["summary"]["uncovered_test_count"], 0)
        self.assertEqual(self.reg["summary"]["uncovered_algo_ids"], [])
        for entry in self.reg["algorithms"]:
            self.assertGreater(entry["verified_at_utc"], "2026-12-22T21:35:10Z")
            self.assertEqual(entry["test_coverage_status"], "covered", entry["algo_id"])
            self.assertTrue(entry.get("test_files"), f"Missing test_files for {entry['algo_id']}")

    def test_rfc3986_space_path_permalink_canonicalization(self):
        for aid in SPACE_PATH_ALGOS:
            entry = self.by_id[aid]
            self.assertIn("%20", entry["permalink"])
            self.assertNotIn("%2520", entry["permalink"])
            self.assertNotIn(" ", entry["permalink"])
            self.assertEqual(rh.validate_permalink_parity(entry), [])
        # Idempotency on already-encoded segments
        idem = rh.canonicalize_rfc3986_permalink(
            "WORLD-OF-METARANG", "contracts-sovereign-assets", "Ariyana%20tower/AriyanaTower.sol", 58, 93
        )
        self.assertEqual(idem, self.by_id["ALG-TOK-05"]["permalink"])

    def test_invariants_for_vesting_contracts_gis_security_and_topology(self):
        # ALG-TOK-03 linear cliff vesting monotonicity & cap
        self.assertEqual(rh.linear_vesting_releasable(1_000, 100, 50, 200, 140, 0), 0)
        mid = rh.linear_vesting_releasable(1_000, 100, 50, 200, 200, 100)
        end = rh.linear_vesting_releasable(1_000, 100, 50, 200, 400, 100)
        self.assertEqual((mid, end), (400, 900))

        # ALG-TOK-10, ALG-MFL-07, ALG-MFL-09, ALG-AI-08 deterministic SHA-256 contract/edge digests
        d1 = rh.deterministic_edge_digest("shared-contracts", "shared-sdk", "LOCKSTEP")
        self.assertEqual(len(d1), 64)
        self.assertEqual(d1, rh.deterministic_edge_digest("shared-contracts", "shared-sdk", "LOCKSTEP"))

        # ALG-GIS-01..04, ALG-GIS-09, ALG-TOK-05, ALG-TOK-09, ALG-XP-08, ALG-SEC-08,09,11 registry invariants
        for aid in EXTENDED_VERIFIED_ALGOS:
            entry = self.by_id[aid]
            self.assertGreaterEqual(len(entry["invariants"]), 1)
            self.assertEqual(len(entry["sha256_ast_fingerprint"]), 64)
            self.assertEqual(rh.validate_permalink_parity(entry), [])


if __name__ == "__main__":
    unittest.main()
