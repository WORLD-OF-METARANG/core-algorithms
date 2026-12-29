import pathlib
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import citizen_dynasty_construction as cdc

DOMAIN_DIRS = (
    "01-tokenomics-economy",
    "02-real-estate-vod",
    "03-governance-had-e-tasar",
    "04-citizen-levels-reputation",
    "05-family-dynasty-minors",
    "06-ai-npc-automation",
    "07-security-compliance",
    "08-spatial-3d-ecosystem",
    "09-sheet-cellular-governance",
)


class TestRcaCitizenDynastyBuildingAndDomainSpecs(unittest.TestCase):
    def test_sec_ca_01_all_eight_bilingual_domain_specifications(self):
        for folder in DOMAIN_DIRS:
            readme = REPO_ROOT / folder / "README.md"
            self.assertTrue(readme.is_file(), f"Missing domain specification {folder}/README.md")
            raw = readme.read_bytes()
            self.assertNotIn(bytes([13, 10]), raw)
            text = raw.decode("utf-8")
            self.assertGreaterEqual(len(text.splitlines()), 18, f"{folder}/README.md must not be a 3-line stub")
            self.assertIn('dir="rtl"', text)
            self.assertIn("ALG-", text)
            self.assertIn("Complexity", text)

    def test_13_tier_citizenship_ceiling_lock_and_guest_restrictions(self):
        guest = cdc.evaluate_citizen_tier(-5, -10, -1, -500)
        self.assertEqual(guest["effectiveLevel"], 0)
        self.assertFalse(guest["canCreateProposal"])
        self.assertFalse(guest["canLeaseCapacity"])
        self.assertEqual(guest["scaledEngineCapacity"], 0)
        self.assertTrue(guest["soulboundPsd"])

        # Micro-transactions <= 1,000,000 Rial must not qualify; > 1,000,000 Rial qualify
        filtered = cdc.evaluate_citizen_tier(
            10, 5, tx_amounts_rial=[500_000, 1_000_000, 1_000_001, 2_500_000], deposited_rial=25_000
        )
        self.assertEqual(filtered["totalScoreScaled"], (10 * 10_000) + (5 * 10_000) + (2 * 30_000) + 25_000)
        ref = cdc.evaluate_citizen_tier(10, 1000, 10, 50_000_000)
        self.assertEqual((ref["totalScoreScaled"], ref["totalScore"]), (60_400_000, 6040.0))

        # Follower lock protects against sudden follower drop & preventDowngrade holds tier
        locked = cdc.evaluate_citizen_tier(
            5, 10, lock_follower_count=True, previous_locked_followers=50, current_level=4, prevent_downgrade=True
        )
        self.assertEqual(locked["effectiveFollowers"], 50)
        self.assertEqual(locked["effectiveLevel"], 4)

        # Level 13 Dadgozar ceiling holds even under extreme capital/activity inputs
        dadgozar = cdc.evaluate_citizen_tier(500_000, 500_000, 100_000, 99_000_000_000)
        self.assertEqual(dadgozar["effectiveLevel"], 13)
        self.assertEqual(dadgozar["scaledEngineCapacity"], 4096 * 1_000_000)
        self.assertTrue(dadgozar["canCreateProposal"])
        self.assertTrue(dadgozar["canLeaseCapacity"])

    def test_family_dynasty_aggregation_and_minor_custody_guards(self):
        agg = cdc.aggregate_family_dynasty(
            {"father": 1, "mother": 1, "spouse": 1, "sister": 2, "brother": 1, "child": 2}
        )
        self.assertEqual(agg["psdReferralReward"], 3_000_000 * 3 + 2_000_000 * 3 + 2_500_000 * 2)
        self.assertEqual(agg["dataStorage"], 7 + 7 + 10 + 8 + 4 + 16)
        self.assertEqual(agg["accumulatedCapitalStorage"], 7 + 7 + 10 + 8 + 4 + 20)
        self.assertEqual(agg["psdReferralProfitBoost"], 3 + 3 + 2 + 6 + 3 + 8)
        self.assertEqual(agg["happinessScaled10"], 2 + 2 + 2 + 6 + 3 + 4)
        self.assertEqual(agg["happiness"], 1.9)
        self.assertTrue(agg["canExecuteFinancialTx"])

        minor = cdc.aggregate_family_dynasty(
            {"father": 1}, is_minor=True, guardian_citizen_id="HM-2000002", citizen_id="HM-2000099"
        )
        self.assertFalse(minor["canExecuteFinancialTx"])
        self.assertFalse(minor["canVoteDao"])
        with self.assertRaises(ValueError):
            cdc.aggregate_family_dynasty({"father": 1}, is_minor=True, guardian_citizen_id="HM-2000099", citizen_id="HM-2000099")
        with self.assertRaises(ValueError):
            cdc.aggregate_family_dynasty({"brother": 1}, citizen_id="HM-2000001", referred_ids=["HM-2000001"])

    def test_building_construction_formula_and_canonical_edge_cases(self):
        res = cdc.compute_building_construction(15, 15, "educational", 3, 10)
        self.assertEqual(res["area"], 225.0)
        self.assertAlmostEqual(res["requiredSatisfactionToStart"], 0.2025, places=6)
        self.assertAlmostEqual(res["completionHours"], 5832.0, places=4)
        self.assertAlmostEqual(res["completionDays"], 243.0, places=4)
        for bad_args in ((0, 10, "residential", 1, 5), (10, 10, "unknown", 1, 5), (10, 10, "commercial", 4, 5)):
            with self.assertRaises(ValueError):
                cdc.compute_building_construction(*bad_args)


if __name__ == "__main__":
    unittest.main()
