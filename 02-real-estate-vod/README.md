# 02 — Real Estate & VOD (Building Construction & Spatial Assets)

This module maintains and versions the algorithms for virtual real estate, building construction, zoning/usage types, density steps, completion timelines, and **VOD** mechanics across the **MetaRang** ecosystem.

---

## 🎯 Scope & Algorithmic Objectives

* **Building Construction Timeline & Start Threshold:** Compute the initial construction start requirement from building dimensions (`width × length`), usage factor, density factor, and constant `100`, then compute completion hours (`× 288,000 / launchedHappiness`) and completion days (`÷ 24`).
* **Zoning & Density Scaling:** Support usage tiers (`residential: 0.1`, `commercial: 0.2`, `educational: 0.3`) and density steps (`G` in `{1, 2, 3}` mapped via `G × 0.1` to `{0.1, 0.2, 0.3}`).
* **VOD & Spatial Integration:** Provide standardized construction outputs for downstream **VOD** property rules and `08-spatial-3d-ecosystem` spatial coordinates.

---

## 📐 Core Formulas & Constants (`v1` Reference)

$$\text{RequiredToStart} = \frac{(\text{Width} \times \text{Length}) \times \text{UsageFactor} \times \text{DensityFactor}}{100}$$

$$\text{CompletionHours} = \frac{\text{RequiredToStart} \times 288{,}000}{\text{LaunchedHappiness}}$$

$$\text{CompletionDays} = \frac{\text{CompletionHours}}{24}$$

* **Usage Factors:** Residential = `0.1`, Commercial = `0.2`, Educational = `0.3`.
* **Density Factor:** `G × 0.1` for density step `G` (`1`, `2`, or `3`).
* **Constants:** Start divisor `100`, hourly completion factor `288,000`, and hours-per-day `24`.

---

## 📊 Reference Scenarios (`LaunchedHappiness = 100`)

| Usage Type | Dimensions (`W × L`) | Density (`G` / Factor) | Required to Start | Completion Hours | Completion Days |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Residential** | `5 × 5` | `1` (`0.1`) | `0.025` | `72` | `3` |
| **Residential** | `5 × 5` | `2` (`0.2`) | `0.05` | `144` | `6` |
| **Residential** | `5 × 5` | `3` (`0.3`) | `0.075` | `216` | `9` |
| **Commercial** | `10 × 10` | `1` (`0.1`) | `0.2` | `576` | `24` |
| **Commercial** | `10 × 10` | `2` (`0.2`) | `0.4` | `1,152` | `48` |
| **Commercial** | `10 × 10` | `3` (`0.3`) | `0.6` | `1,728` | `72` |
| **Educational** | `15 × 15` | `1` (`0.1`) | `0.675` | `1,944` | `81` |
| **Educational** | `15 × 15` | `2` (`0.2`) | `1.35` | `3,888` | `162` |
| **Educational** | `15 × 15` | `3` (`0.3`) | `2.025` | `5,832` | `243` |

---

 🧩 Recommended Module Layout

text
02-real-estate-vod/
├── raw/
│   └── building-construction-v1.xlsx   # Raw reference spreadsheet for building construction
├── src/
│   └── buildingConstruction.ts         # TypeScript implementation of construction calculations


🔄 Current Status & Update Roadmap (v2)

    Current Status: Extracted baseline construction formulas, reference scenarios, and TypeScript calculation logic within core-algorithms.

    Upcoming Updates:

        Clarify column/constant naming and convert calculations to exact scaled/integer arithmetic to prevent floating-point drift.

        Define system behavior when LaunchedHappiness changes mid-construction.

        Connect building metrics to 01-tokenomics-economy, 03-governance-had-e-tasar, and 08-spatial-3d-ecosystem.



├── docs/
│   └── building-construction-spec.md   # Extended notes, dynamic happiness rules, and VOD integration
└── README.md




👨‍💻 Author & Maintainer

    Name: Parsa Abolhasani Rad

    Role: Senior Blockchain Developer & Full-Stack Web3 Engineer

    Affiliation: Member of the Iran Blockchain Association

    GitHub: https://github.com/ParsaAbolhasani

    LinkedIn: https://www.linkedin.com/in/parsa-abolhasani-rad-


    
