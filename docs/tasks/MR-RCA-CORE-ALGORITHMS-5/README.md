# Task Handoff — `MR-RCA-CORE-ALGORITHMS-5` (`WORLD-OF-METARANG/core-algorithms` · `REPO-005`)

- **Task-UIDs:** `MR-RCA-CORE-ALGORITHMS-5`, `MR-FIX-COREAL-SEC-CA-04`, `MR-FIX-COREAL-SEC-CA-05`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)
- **Issue Linkage:** `Closes #11`, `Closes #12`, `Refs #5`, `Refs WORLD-OF-METARANG/task-hub#166`, `Refs WORLD-OF-METARANG/task-hub#81`

## 🇬🇧 English Technical Summary & Root-Cause Remediation

1. **`[CI-ALERT]` Workflow Hardening & Deterministic `ci-python` Execution (`#5` / `task-hub#166`):**
   - Root cause of Run `#17` (`49186887487`) was an uncaught `HttpError 403` on read-only fork PR comment creation in `governance-gate`, compounded on `origin/main` by missing workflow-root default-deny `permissions: {}`, missing `GEMINI_API_KEY_POOL` failover wiring in `.github/workflows/metarang-core.yml`, workflow-wide write permissions in `.github/workflows/auto-sync-algorithms.yml`, and absence of `requirements.txt` (which caused `auto-ci / ci-python` to skip `tests/` on Pull Requests).
   - Synchronized `.github/workflows/metarang-core.yml` with canonical `ci-actions@v2` (`v2.5.0`), enforced root `permissions: {}` and job-scoped permissions on `.github/workflows/auto-sync-algorithms.yml` (preserving 40-char action SHAs, `concurrency:`, `[skip-doc-sync]` / `[skip ci]` anti-loop guards, `GH006` fallback PR branch handling, and zero `${{ ... }}` shell interpolation in `run:`), and added `requirements.txt` (`pytest==9.2.0`).
2. **Constitutional `GNU AGPL-3.0-only` Hygiene & Control-Plane Metadata (`SEC-CA-04` / `#11`):**
   - Added canonical `GNU AFFERO GENERAL PUBLIC LICENSE Version 3` (`LICENSE`), LF-enforcing `.gitattributes`, `metarang.dna.json` (`2.1.0`, mapping `REPO-005` and operational alias `REPO-015`), and `AGENTS.md` (`v2.9.0` Autonomous Preflight Bootloader).
3. **Scratch Probe Removal & Bytecode Guard (`SEC-CA-05` / `#12`):**
   - Removed tracked scratch artifact `E2E_HEALTHCHECK.md` and hardened `.gitignore` (`__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `.venv/`, `.env*`, `.DS_Store`, `E2E_HEALTHCHECK*`).
4. **Deterministic Regression Suite (`AUD-04` + `CG-ALGO-01`):**
   - Added `tests/test_core_algorithms_ci_and_hygiene.py` (`<= 140 LOC`, LF) verifying workflow invariants, `LICENSE`, scratch/bytecode absence, `metarang.dna.json`, `AGENTS.md`, `GEMINI.md`, and `catalog/algorithms-registry.json` (`>= 65` entries + `ALG-AI-10` AST parity).

### Local Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/extract_org_algorithms.py --check
PYTHONDONTWRITEBYTECODE=1 pytest -v tests/
```

---

<div dir="rtl" lang="fa-IR">

## 🇮🇷 خلاصه فنی و رفع ریشه‌ای خطاها (فارسی)

۱. **پایدارسازی ورک‌فلوهای CI و فعال‌سازی قطعی `auto-ci / ci-python` (`#5` و `task-hub#166`):**
   - در هر دو فایل `.github/workflows/metarang-core.yml` و `.github/workflows/auto-sync-algorithms.yml` سیاست `permissions: {}` در ریشه ورک‌فلو، مجوزهای حداقل‌سطح در سطح Job، پین ۴۰ کاراکتری SHA اکشن‌ها، قفل هم‌زمانی (`concurrency`)، محافظ ضدحلقه `[skip-doc-sync]` / `[skip ci]` و مسیر جایگزین `GH006` اعمال شد و با افزودن `requirements.txt` اجرای خودکار `pytest` در تمام PRها تضمین گردید.
۲. **رفع یافته‌های بهداشت مخزن `SEC-CA-04` (`#11`) و `SEC-CA-05` (`#12`):**
   - متن کامل لایسنس `GNU AGPL-3.0-only` در `LICENSE`، فایل `.gitattributes` با اجبار `LF`، مانیفست `metarang.dna.json` (`v2.1.0`) و راهنمای `AGENTS.md` (`v2.9.0`) اضافه شد؛ فایل کاوشگر موقت `E2E_HEALTHCHECK.md` حذف و `.gitignore` سخت‌سازی گردید و تست رگرسیون قطعی `tests/test_core_algorithms_ci_and_hygiene.py` افزوده شد.

</div>
