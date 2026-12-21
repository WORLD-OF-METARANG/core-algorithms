# Task Handoff — `MR-STAGE2-LIVING-CONSTITUTION-AND-CORE-ALGORITHMS` (`WORLD-OF-METARANG/core-algorithms`)

- **Task-UID:** `MR-STAGE2-LIVING-CONSTITUTION-AND-CORE-ALGORITHMS`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)
- **Master Hub Issue:** `Refs WORLD-OF-METARANG/task-hub#141`
- **Sub-Issue:** `Closes WORLD-OF-METARANG/core-algorithms#14`

## English — Architectural Deliverables
1. **Deep 41-Repository Algorithm Extractor (`scripts/extract_org_algorithms.py` + `scripts/algorithm_specs.json`)**:
   - Dynamically resolves all active repositories from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` (zero hardcoded repo counts).
   - Extracted **65 concrete algorithms across all 41/41 repositories** (45 invariant-locked, 9 uncovered flagged) with real start/end lines, clickable GitHub `#Lstart-Lend` permalinks, normalized `sha256_ast_fingerprint`, complexity bounds, and test coverage audit.
2. **Schema-Validated Registry & 7 Bilingual Category Dossiers**:
   - `schema/algorithm-entry.schema.json` (JSON Schema 2020-12)
   - `catalog/algorithms-registry.json` + `catalog/README.md`
   - Bilingual EN/FA dossiers across all 7 categories: `consensus-and-dao`, `tokenomics-and-defi`, `meritocracy-and-xp`, `compilers-iot-and-parallelism`, `spatial-3d-and-gis`, `security-crypto-and-networking`, `ai-graph-and-observability`.
3. **Automated Post-Merge Sync Workflow (`.github/workflows/auto-sync-algorithms.yml`)**:
   - Listens to `repository_dispatch` (`algorithm-registry-sync`) and `workflow_dispatch`, fetches updated files via GitHub API (`--sync-repo <slug> --remote`), refreshes fingerprints/permalinks/dossiers, runs `pytest`, and commits cleanly with `[skip-doc-sync] [skip ci]`.
4. **Autonomous Preflight Bootloader & Tests**:
   - Updated `GEMINI.md` with the Autonomous Preflight Bootloader and added `tests/test_algorithms_registry.py`.

<div dir="rtl">

## فارسی — خلاصه تحویل مهندسی
۱. **استخراج‌گر عمیق ۴۱ مخزن (`scripts/extract_org_algorithms.py`)**: استخراج **۶۵ الگوریتم واقعی از هر ۴۱/۴۱ مخزن فعال سازمان** با لینک خطی گیت‌هاب، اثرانگشت `SHA-256` و ممیزی پوشش تست.
۲. **رجیستری معتبر و ۷ پرونده دوزبانه دسته‌بندی‌شده (`catalog/<category>/README.md`)** منطبق با اسکیمای `schema/algorithm-entry.schema.json`.
۳. **ورک‌فلو همگام‌سازی خودکار پس از ادغام (`.github/workflows/auto-sync-algorithms.yml`)** برای دریافت رویداد `algorithm-registry-sync` و به‌روزرسانی خودکار اثرانگشت و مستندات.

</div>

## Local Verification Commands
```bash
python3 -B scripts/extract_org_algorithms.py --check
python3 -B -m pytest -v tests/
```
