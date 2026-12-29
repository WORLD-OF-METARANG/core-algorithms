#!/usr/bin/env python3
"""Deterministic 13-Tier Citizenship, Family Dynasty & Building Construction Models (RCA-CORE-ALGORITHMS-4)."""
from __future__ import annotations
from decimal import Decimal
from typing import Any

SCORE_SCALE = 10_000
ENGINE_CAPACITY_SCALE = 1_000_000
MAX_CITIZEN_LEVEL = 13
MIN_QUALIFYING_TX_RIAL = 1_000_000
TIER_THRESHOLDS_SCALED: tuple[int, ...] = (
    0, 100_000, 500_000, 1_500_000, 4_000_000, 10_000_000, 25_000_000,
    60_000_000, 140_000_000, 300_000_000, 650_000_000, 1_300_000_000, 2_600_000_000, 5_000_000_000,
)
TIER_BASE_CAPACITY: tuple[int, ...] = (0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096)
FAMILY_V1_PARAMS: dict[str, tuple[int, int, int, int, int]] = {
    "father": (3_000_000, 7, 7, 3, 2),
    "mother": (3_000_000, 7, 7, 3, 2),
    "spouse": (3_000_000, 10, 10, 2, 2),
    "sister": (2_000_000, 4, 4, 3, 3),
    "brother": (2_000_000, 4, 4, 3, 3),
    "child": (2_500_000, 8, 10, 4, 2),
}
USAGE_FACTORS: dict[str, Decimal] = {
    "residential": Decimal("0.1"),
    "commercial": Decimal("0.2"),
    "educational": Decimal("0.3"),
}


def evaluate_citizen_tier(
    presence_hours: int,
    followers_count: int,
    qualifying_tx_count: int = 0,
    deposited_rial: int = 0,
    *,
    tx_amounts_rial: list[int] | None = None,
    lock_follower_count: bool = False,
    previous_locked_followers: int = 0,
    current_level: int = 0,
    prevent_downgrade: bool = True,
) -> dict[str, Any]:
    h = max(0, int(presence_hours))
    f_raw = max(0, int(followers_count))
    f_eff = max(f_raw, max(0, int(previous_locked_followers))) if lock_follower_count else f_raw
    if tx_amounts_rial is not None:
        q_tx = sum(1 for amt in tx_amounts_rial if int(amt) > MIN_QUALIFYING_TX_RIAL)
    else:
        q_tx = max(0, int(qualifying_tx_count))
    d_rial = max(0, int(deposited_rial))
    score_scaled = (h * SCORE_SCALE) + (f_eff * SCORE_SCALE) + (q_tx * 3 * SCORE_SCALE) + d_rial
    resolved = 0
    for lvl, threshold in enumerate(TIER_THRESHOLDS_SCALED):
        if score_scaled >= threshold:
            resolved = lvl
    resolved = min(MAX_CITIZEN_LEVEL, resolved)
    clamped_cur = min(MAX_CITIZEN_LEVEL, max(0, int(current_level)))
    effective = max(resolved, clamped_cur) if prevent_downgrade else resolved
    base_cap = TIER_BASE_CAPACITY[effective]
    return {
        "totalScoreScaled": score_scaled,
        "totalScore": score_scaled / SCORE_SCALE,
        "effectiveFollowers": f_eff,
        "resolvedLevel": resolved,
        "effectiveLevel": effective,
        "baseCapacity": base_cap,
        "scaledEngineCapacity": base_cap * ENGINE_CAPACITY_SCALE,
        "canCreateProposal": effective > 0,
        "canLeaseCapacity": effective > 0,
        "soulboundPsd": True,
    }


def aggregate_family_dynasty(
    role_counts: dict[str, int],
    *,
    is_minor: bool = False,
    guardian_citizen_id: str | None = None,
    citizen_id: str = "HM-2000001",
    referred_ids: list[str] | None = None,
) -> dict[str, Any]:
    if referred_ids and citizen_id in set(referred_ids):
        raise ValueError("Self-referral loop forbidden in family dynasty")
    if is_minor and (not guardian_citizen_id or guardian_citizen_id == citizen_id):
        raise ValueError("Minor account requires distinct verified guardian")
    psd = data = cap = boost = hap10 = 0
    for role, (p_val, d_val, k_val, b_val, h_val) in FAMILY_V1_PARAMS.items():
        cnt = max(0, int(role_counts.get(role, 0)))
        if role in ("father", "mother") and cnt > 1:
            raise ValueError(f"Biological parent cardinality exceeded for {role}")
        psd += cnt * p_val
        data += cnt * d_val
        cap += cnt * k_val
        boost += cnt * b_val
        hap10 += cnt * h_val
    return {
        "psdReferralReward": psd,
        "dataStorage": data,
        "accumulatedCapitalStorage": cap,
        "psdReferralProfitBoost": boost,
        "happinessScaled10": hap10,
        "happiness": hap10 / 10.0,
        "soulboundPsd": True,
        "canExecuteFinancialTx": not is_minor,
        "canVoteDao": not is_minor,
    }


def compute_building_construction(
    width_meters: float, length_meters: float, usage: str, density_step: int, launched_happiness: float
) -> dict[str, float]:
    w, l, h = Decimal(str(width_meters)), Decimal(str(length_meters)), Decimal(str(launched_happiness))
    if w <= 0 or l <= 0 or h <= 0 or usage not in USAGE_FACTORS or density_step not in (1, 2, 3):
        raise ValueError("Invalid building construction parameters")
    area = w * l
    req_start = (area * USAGE_FACTORS[usage] * (Decimal(density_step) * Decimal("0.1"))) / Decimal(100)
    hours = (req_start * Decimal(288_000)) / h
    return {
        "area": float(area),
        "requiredSatisfactionToStart": float(req_start),
        "completionHours": float(hours),
        "completionDays": float(hours / Decimal(24)),
    }
