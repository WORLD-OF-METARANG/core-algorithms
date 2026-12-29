import pathlib
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import had_e_tasar_and_spatial_models as hsm


class TestHadETasarAndSpatialProofs(unittest.TestCase):
    """Deterministic proof suite verifying ALG-DAO-01, ALG-DAO-02, ALG-DAO-03, ALG-GIS-05, ALG-GIS-06, ALG-GIS-07, ALG-GIS-08."""

    def test_alg_dao_01_progressive_vote_decay_and_burn_boost(self):
        self.assertEqual(hsm.compute_progressive_vote_impact(0, 0.5), 0.0)
        self.assertEqual(hsm.compute_progressive_vote_impact(-100, 0.2), 0.0)
        base = hsm.compute_progressive_vote_impact(4_000, burn_ratio=0.0, max_cap=500.0)
        boosted = hsm.compute_progressive_vote_impact(4_000, burn_ratio=1.0, max_cap=500.0)
        self.assertGreater(boosted, base)
        whale = hsm.compute_progressive_vote_impact(10_000_000, burn_ratio=1.0, max_cap=500.0)
        self.assertLessEqual(whale, 500.0)

    def test_alg_dao_02_collusion_risk_bounds_and_flagging(self):
        disjoint = hsm.evaluate_collusion_risk_score({"p1", "p2"}, {"p3", "p4"}, temporal_correlation=0.1)
        self.assertLess(disjoint["score"], 0.75)
        self.assertFalse(disjoint["flagged"])
        coordinated = hsm.evaluate_collusion_risk_score({"p1", "p2", "p3"}, {"p1", "p2", "p3"}, temporal_correlation=0.95)
        self.assertGreaterEqual(coordinated["score"], 0.75)
        self.assertLessEqual(coordinated["score"], 1.0)
        self.assertTrue(coordinated["flagged"])

    def test_alg_dao_03_monotonic_ownable2step_progression(self):
        self.assertEqual(hsm.advance_citizen_step_monotonic(3, 13, caller_is_owner=True), 4)
        with self.assertRaises(PermissionError):
            hsm.advance_citizen_step_monotonic(3, 13, caller_is_owner=False)
        with self.assertRaises(ValueError):
            hsm.advance_citizen_step_monotonic(13, 13, caller_is_owner=True)

    def test_alg_gis_05_06_07_08_spatial_kinematics_and_room_allocation(self):
        pt = hsm.select_collision_free_spawn(
            [(0.0, 0.0, 0.0), (5.0, 0.0, 0.0), (12.0, 0.0, 0.0)],
            [(0.5, 0.0, 0.0), (4.5, 0.0, 0.0)],
            min_radius=2.5,
        )
        self.assertEqual(pt, (12.0, 0.0, 0.0))
        with self.assertRaises(RuntimeError):
            hsm.select_collision_free_spawn([(0.0, 0.0, 0.0)], [(0.2, 0.0, 0.0)], min_radius=2.0)

        idle_audio = hsm.modulate_spatial_footstep_audio(0.02, 5.0)
        self.assertEqual(idle_audio["gain"], 0.0)
        run_audio = hsm.modulate_spatial_footstep_audio(4.5, 10.0, max_hear_m=40.0)
        self.assertGreater(run_audio["gain"], 0.0)
        self.assertLessEqual(run_audio["gain"], 1.0)

        self.assertTrue(hsm.validate_vehicle_spawn_bounds("HM-1", "HM-1", 0.4, 0))
        self.assertFalse(hsm.validate_vehicle_spawn_bounds("HM-1", "HM-2", 0.4, 0))
        self.assertFalse(hsm.validate_vehicle_spawn_bounds("HM-1", "HM-1", 0.1, 0))

        room = hsm.allocate_least_loaded_game_room(
            [
                {"id": "srv-b", "zone": "aryana", "healthy": True, "active": 40, "capacity": 100},
                {"id": "srv-a", "zone": "aryana", "healthy": True, "active": 15, "capacity": 100},
                {"id": "srv-down", "zone": "aryana", "healthy": False, "active": 0, "capacity": 100},
            ],
            zone="aryana",
        )
        self.assertEqual(room, "srv-a")


if __name__ == "__main__":
    unittest.main()
