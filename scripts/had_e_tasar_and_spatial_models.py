#!/usr/bin/env python3
"""Deterministic Reference Proofs for Had-e-Tasar DAO & 3D Spatial Allocation (SEC-CA-02)."""
from __future__ import annotations
import math
from typing import Any


def compute_progressive_vote_impact(
    raw_stake: float, burn_ratio: float = 0.0, max_cap: float = 1000.0, knee: float = 10_000.0, decay_rate: float = 0.00005
) -> float:
    """ALG-DAO-01: Sub-linear progressive influence decay preventing whale capture."""
    if raw_stake <= 0 or max_cap <= 0:
        return 0.0
    clamped_burn = min(1.0, max(0.0, float(burn_ratio)))
    excess = max(0.0, float(raw_stake) - max(0.0, float(knee)))
    impact = math.sqrt(float(raw_stake)) * (1.0 + 0.5 * clamped_burn) * math.exp(-max(0.0, decay_rate) * excess)
    return min(float(max_cap), max(0.0, impact))


def evaluate_collusion_risk_score(votes_a: set[str], votes_b: set[str], temporal_correlation: float) -> dict[str, Any]:
    """ALG-DAO-02: Bounded [0, 1] pairwise ballot overlap & temporal burst collusion scorer."""
    union = votes_a | votes_b
    jaccard = (len(votes_a & votes_b) / len(union)) if union else 0.0
    tau = min(1.0, max(0.0, float(temporal_correlation)))
    score = min(1.0, max(0.0, 0.65 * jaccard + 0.35 * tau))
    return {"score": round(score, 6), "flagged": score >= 0.75}


def advance_citizen_step_monotonic(current_step: int, max_step: int, caller_is_owner: bool) -> int:
    """ALG-DAO-03: Strict +1 Ownable2Step monotonic progression without downgrade."""
    if not caller_is_owner:
        raise PermissionError("Ownable2Step caller unauthorized")
    if current_step < 0 or current_step >= max_step:
        raise ValueError("Step ceiling reached or invalid state")
    return current_step + 1


def select_collision_free_spawn(
    candidates: list[tuple[float, float, float]], active_avatars: list[tuple[float, float, float]], min_radius: float = 2.0
) -> tuple[float, float, float]:
    """ALG-GIS-05: Select spawn point maximizing separation >= min_radius from active avatars."""
    if not candidates:
        raise ValueError("No spawn candidates available")
    if not active_avatars:
        return candidates[0]
    best_pt = None
    best_dist = -1.0
    for pt in candidates:
        nearest = min(math.dist(pt, av) for av in active_avatars)
        if nearest >= min_radius and nearest > best_dist:
            best_pt, best_dist = pt, nearest
    if best_pt is None:
        raise RuntimeError("All spawn points obstructed within safety radius")
    return best_pt


def modulate_spatial_footstep_audio(speed_mps: float, distance_m: float, max_hear_m: float = 35.0) -> dict[str, float]:
    """ALG-GIS-06: Velocity-gated cadence and inverse-distance clamped spatial gain."""
    spd = max(0.0, float(speed_mps))
    dist = max(0.0, float(distance_m))
    if spd < 0.1 or dist >= max_hear_m:
        return {"gain": 0.0, "cadenceHz": 0.0}
    gain = max(0.0, min(1.0, 1.0 - (dist / max_hear_m))) * min(1.0, spd / 6.0)
    return {"gain": round(gain, 4), "cadenceHz": round(min(3.5, 0.8 + 0.35 * spd), 4)}


def validate_vehicle_spawn_bounds(
    owner_id: str, requester_id: str, ground_clearance_m: float, obstacles_in_aabb: int
) -> bool:
    """ALG-GIS-07: Enforce parcel ownership, clearance >= 0.25m, and zero AABB collisions."""
    return bool(owner_id and owner_id == requester_id and ground_clearance_m >= 0.25 and obstacles_in_aabb == 0)


def allocate_least_loaded_game_room(servers: list[dict[str, Any]], zone: str) -> str:
    """ALG-GIS-08: Deterministic lowest load-ratio healthy server allocator for target zone."""
    eligible = [
        s for s in servers
        if s.get("healthy") and s.get("zone") == zone and int(s.get("capacity", 0)) > int(s.get("active", 0)) >= 0
    ]
    if not eligible:
        raise LookupError(f"No healthy capacity in zone {zone}")
    eligible.sort(key=lambda s: (int(s["active"]) / int(s["capacity"]), str(s["id"])))
    return str(eligible[0]["id"])
