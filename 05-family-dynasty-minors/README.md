# 05 — Family Dynasty & Minors Custodial Specifications (`RCA-CORE-ALGORITHMS-4`)

<div dir="rtl">
<strong>۰۵ — الگوریتم سلسله خانوادگی (Dynasty)، حساب فرزندان صغیر (Minors) و پاداش PSD</strong><br/>
تجمیع قطعی پاداش معرفی اعضای خانواده، ظرفیت داده و سرمایه، ضریب سود و شاخص شادی در مقیاس عدد صحیح.
</div>

## 1. Six-Role Family Dynasty Aggregation Model (`ALG-XP-07`)

For non-negative verified member counts $n_r = \max(0, c_r)$ across roles $r \in \{\text{father}, \text{mother}, \text{spouse}, \text{sister}, \text{brother}, \text{child}\}$:

| Role ($r$) | `PSD` Reward ($P_r$) | Data ($D_r$) | Capital ($K_r$) | `PSD` Boost ($B_r$) | Happiness ($H_r$, `x10` scaled) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `father` / `mother` | `3,000,000` | `7` | `7` | `3` | `0.2` (`2`) |
| `spouse` | `3,000,000` | `10` | `10` | `2` | `0.2` (`2`) |
| `sister` / `brother` | `2,000,000` | `4` | `4` | `3` | `0.3` (`3`) |
| `child` | `2,500,000` | `8` | `10` | `4` | `0.2` (`2`) |

$$\text{Total}_{X} = \sum_{r} n_r \cdot X_r \quad (X \in \{P, D, K, B\}), \qquad \text{Total}_{\text{happiness}} = \frac{1}{10} \sum_{r} n_r \cdot (10 H_r)$$

## 2. Minor Custodial Guardrails & Anti-Sybil Invariants
- **Minor Account Protection (`age < 18`):** Requires verified guardian linkage (`guardian_citizen_id != minor_citizen_id`), restricts direct financial withdrawals and DAO voting (`can_execute_financial_tx = false`, `can_vote_dao = false`), and preserves `Soulbound` `PSD` non-transferability (`[GOV-SPEC-002]`).
- **Anti-Self-Referral Guard:** Rejects any dynasty link where `referrer_id == member_id` or role cardinality violates biological parent/spouse bounds (`father <= 1`, `mother <= 1`).
- **Time / Space Complexity:** $O(1)$ exact scaled integer aggregation across the 6 bounded family roles (`scripts/citizen_dynasty_construction.py`).
- **Catalog Dossier:** [`catalog/meritocracy-and-xp/README.md`](../catalog/meritocracy-and-xp/README.md)
