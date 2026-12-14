# 05 — Family Dynasty & Minors

This module maintains and versions the algorithms for **family lineage/dynasty**, kinship relationships, referral rewards, data and capital storage, referral reward profit boosts, happiness impacts, and rules governing **minor accounts (`Minors`)** across the **MetaRang** ecosystem.

---

## 🎯 Scope & Algorithmic Objectives

* **Family Dynasty Modeling:** Define how each referred family member impacts user and ecosystem metrics.
* **Alignment with Soulbound `PSD` Reputation:** Calculate `PSD` referral rewards and referral reward profit boosts while respecting the non-transferable (`Soulbound` — `[GOV-SPEC-002]`) nature of `PSD`.
* **Storage & Happiness Mechanics:** Compute member impacts on **Data Storage**, **Accumulated Capital Storage**, and **Happiness** across interacting modules.
* **Minors Rules & Progression:** Define restrictions, access tiers, guardianship/oversight rules, and growth paths for minor accounts (`Minors`) in the ecosystem.

---

## 📊 Baseline Family Member Parameters (`v1` Reference)

In the baseline family lineage reference model, the following values are defined across six family roles:

| Family Member | Referral Reward per Member (`PSD`) | Data Storage | Accumulated Capital Storage | PSD Referral Reward Profit Boost | Happiness |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Father** | `3,000,000` | `7` | `7` | `3` | `0.2` |
| **Mother** | `3,000,000` | `7` | `7` | `3` | `0.2` |
| **Spouse** | `3,000,000` | `10` | `10` | `2` | `0.2` |
| **Sister** | `2,000,000` | `4` | `4` | `3` | `0.3` |
| **Brother** | `2,000,000` | `4` | `4` | `3` | `0.3` |
| **Child** | `2,500,000` | `8` | `10` | `4` | `0.2` |

---

## 🧩 Recommended Module Layout

```text
05-family-dynasty-minors/
├── raw/
│   └── family-lineage-v1.xlsx      # Raw reference spreadsheet for family lineage parameters
├── src/
│   └── familyLineage.ts            # TypeScript implementation of family lineage impact logic
├── docs/
│   └── family-lineage-spec.md      # Extended specifications, edge cases, and minors rules
└── README.md
