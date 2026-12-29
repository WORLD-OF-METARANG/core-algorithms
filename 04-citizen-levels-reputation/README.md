# 04 — Citizen Levels, 13-Tier Scoring & Reputation (`RCA-CORE-ALGORITHMS-4`)

<div dir="rtl">
<strong>۰۴ — الگوریتم امتیازدهی شهروندی، سقف ۱۳ سطحی (دادگزار) و اعتبار Soulbound</strong><br/>
محاسبه قطعی امتیاز در مقیاس صحیح <code>10,000</code>، قفل نوسان دنبال‌کنندگان، منع تنزل سطح و محدودیت‌های سطح ۰ (مهمان).
</div>

## 1. Fixed-Point 13-Tier Citizen Scoring Model (`0`..`13` Dadgozar Ceiling)

- **Clamped Non-Negative Inputs:** Presence hours $H \ge 0$, effective followers $F_{\text{eff}} \ge 0$ (when `lockFollowerCount` is enabled, $F_{\text{eff}} = \max(F, F_{\text{locked\_prev}})$), qualifying commission-generating transactions $Q_{\text{tx}} \ge 0$ strictly above `1,000,000` Rial (`MIN_QUALIFYING_TX_RIAL`), and deposited capital $D_{\text{rial}} \ge 0$.
- **Exact `10,000`-Scaled Integer Arithmetic (`SCALE = 10,000`):**
  $$S_{\text{scaled}} = H \cdot w_H + F_{\text{eff}} \cdot w_F + Q_{\text{tx}} \cdot w_Q + \left\lfloor \frac{D_{\text{rial}}}{10{,}000} \right\rfloor, \qquad S_{\text{final}} = \frac{S_{\text{scaled}}}{10{,}000}$$
- **13-Tier Mapping & Monotonic Upgrade Guard (`ALG-DAO-03`, `ALG-XP-01..08`):**
  - Resolves $L_{\text{raw}} \in \{0, 1, \dots, 13\}$ against monotonically increasing tier thresholds capped at **`Level 13` (`Dadgozar`, `MAX_CITIZEN_LEVEL = 13`)**.
  - When `preventDowngrade = true`, effective level is $L_{\text{eff}} = \min(13, \max(L_{\text{raw}}, L_{\text{current}}))$.
  - **Tier-0 (`Guest`) Lockout:** `canCreateProposal = (L_eff > 0)`, `canLeaseCapacity = (L_eff > 0)`, `scaledEngineCapacity = baseCapacity(L_eff) * 1,000,000`, and `soulboundPsd = true` (`[GOV-SPEC-002]`).

## 2. Complexity Bounds & Reference Verification
- **Time / Space Complexity:** $O(1)$ integer arithmetic with zero IEEE-754 rounding drift (`scripts/citizen_dynasty_construction.py`).
- **Catalog Dossier:** [`catalog/meritocracy-and-xp/README.md`](../catalog/meritocracy-and-xp/README.md) · [`catalog/consensus-and-dao/README.md`](../catalog/consensus-and-dao/README.md)
