# Task Handoff — `GOV-WAVE-02` Slice `2/3` (`WORLD-OF-METARANG/core-algorithms`)

<div dir="rtl">
<strong>مستند تحویل تسک موج دوم حاکمیتی (اسلایس ۲ از ۳ — مخزن core-algorithms)</strong><br/>
تکمیل مشخصات ریاضی دوزبانه در ۸ شاخه تخصصی، مدل‌های مرجع ۱۳ سطحی شهروندی، سلسله خانوادگی، ساخت‌وساز، حد تأثیر، پوشش کامل ۶۵/۶۵ رجیستری الگوریتم‌ها و فعال‌سازی قفل Ruleset شاخه اصلی.
</div>

## 1. Remediated Findings & Paired Issues
- **`GOV-PLANE-ADMINLOCK-COREALGORI` (`task-hub#273`, `core-algorithms#24`):** Active `~DEFAULT_BRANCH` Repository Ruleset (`id=30819168`, zero human bypasses, `Integration#6097802` only) attested in `docs/governance/adminlock-core-algorithms-attestation.json`.
- **`RCA-CORE-ALGORITHMS-4` (`task-hub#165`, `core-algorithms#4`):** 13-Tier Citizenship (`10,000`-scaled fixed-point integer math, `Level 13` Dadgozar cap, Tier-0 Guest lockout), 6-role Family Dynasty & Minors custodial guards, and Building Construction (`5,832h / 243d`) in `scripts/citizen_dynasty_construction.py`.
- **`SEC-CA-01` (`task-hub#274`, `core-algorithms#8`):** Bilingual mathematical specifications across `01-tokenomics-economy` through `08-spatial-3d-ecosystem`.
- **`SEC-CA-02` (`task-hub#275`, `core-algorithms#9`):** `Had-e-Tasar` progressive decay, anti-collusion risk scorer, and 3D spatial kinematics/allocator proofs in `scripts/had_e_tasar_and_spatial_models.py`.
- **`BUG-CA-REGISTRY-FRESHNESS-COV-01` (`task-hub#276`):** Canonical RFC-3986 `%20` permalinks (`ALG-TOK-05`, `ALG-GIS-05..07`), refreshed `2026-12-29T18:33:35Z` catalog metadata, and `65/65` test coverage with `0` mutated `CG-ALGO-01` SHA-256 AST fingerprints.

## 2. Local Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/extract_org_algorithms.py --check
PYTHONDONTWRITEBYTECODE=1 pytest -v tests/
```
