# Meritocracy Ledger, Proportional XP & Accountability Scoring (`meritocracy-and-xp`)

<div dir="rtl"><strong>شایسته‌سالاری، امتیاز XP نسبی و پاسخ‌گویی</strong> — رده تخصصی الگوریتم‌های استخراج‌شده از مخازن فعال سازمان <code>WORLD-OF-METARANG</code></div>

> **Verified At (UTC):** `2026-12-30T11:10:13Z` · **Algorithms in Category:** `8` · **Registry:** [`../algorithms-registry.json`](../algorithms-registry.json)

| Algo ID | Title (EN / FA) | Repo & Permalink | Lang | Complexity (T / S) | Lock | Test Coverage | SHA-256 AST Fingerprint |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`ALG-XP-01`** | Meritocracy Ledger: Multi-Author Proportional Split, +20% Supervisor Credit & Flat Profiles<br/>دفترکل شایسته‌سالاری: تقسیم نسبی نویسندگان، پاداش ۲۰٪ ناظر و پروفایل یکتا | [`task-hub/scripts/rebuild_ledgers.py#L79-L101`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/scripts/rebuild_ledgers.py#L79-L101) | `Python` | `O(E log E)` / `O(E + U)` | 🔒 Locked | ✅ covered | `d53ec30a704c2536` |
| **`ALG-XP-02`** | 75% Self-Remediated Penalty Forgiveness & Regression Verification Engine<br/>موتور بخشش ۷۵٪ خوداصلاحی و راستی‌آزمایی تست رگرسیون | [`task-hub/worker/src/self-remediation.js#L52-L75`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/worker/src/self-remediation.js#L52-L75) | `JavaScript` | `O(C + F)` / `O(C)` | 🔒 Locked | ✅ covered | `426869fcd8e1f1c7` |
| **`ALG-XP-03`** | Owner-Authenticated Accountability Defense Appeal Verifier<br/>راستی‌آزمای احرازهویت‌شده اعتراض و دفاعیه پاسخ‌گویی | [`task-hub/worker/src/accountability-appeals.js#L33-L48`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/worker/src/accountability-appeals.js#L33-L48) | `JavaScript` | `O(I)` / `O(1)` | 🔒 Locked | ✅ covered | `f37b9900024e4e3f` |
| **`ALG-XP-04`** | Chronological Fault Escalation Multiplier (1.0x -> 1.5x -> 2.25x -> 3.5x)<br/>ضریب تشدید خطای تکرارشونده زمانی (1.0x -> 1.5x -> 2.25x -> 3.5x) | [`task-hub/scripts/mfl_parallel_engine.py#L117-L124`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/scripts/mfl_parallel_engine.py#L117-L124) | `Python` | `O(1)` / `O(1)` | 🔒 Locked | ✅ covered | `20bd2fd618419360` |
| **`ALG-XP-05`** | FAQHub Q&A Author Reputation & Bounty Scoring Ranker<br/>رتبه‌بندی امتیاز و پاداش پاسخ‌دهندگان مرکز پرسش و پاسخ | [`faqhub-api/app/Http/Controllers/Api/AuthorController.php#L12-L12`](https://github.com/WORLD-OF-METARANG/faqhub-api/blob/main/app/Http/Controllers/Api/AuthorController.php#L12-L12) | `PHP` | `O(A log A)` / `O(A)` | 🔓 Tracked | ✅ covered | `7f85255dfba5ad9d` |
| **`ALG-XP-06`** | Citizen Level Threshold & Dynasty Progression Service<br/>سرویس آستانه سطح شهروندی و سلسله خاندانی | [`core-microservices/services/levels-service/internal/service/level_service.go#L54-L91`](https://github.com/WORLD-OF-METARANG/core-microservices/blob/main/services/levels-service/internal/service/level_service.go#L54-L91) | `Go` | `O(L)` / `O(1)` | 🔓 Tracked | ✅ covered | `62a32eaaf55c2bda` |
| **`ALG-XP-07`** | Dynasty Creation, Membership & Permission Governance Engine<br/>موتور تشکیل خاندان، عضویت و مجوزهای دودمانی | [`core-microservices/services/dynasty-service/internal/service/dynasty_service.go#L43-L87`](https://github.com/WORLD-OF-METARANG/core-microservices/blob/main/services/dynasty-service/internal/service/dynasty_service.go#L43-L87) | `Go` | `O(1)` / `O(1)` | 🔓 Tracked | ✅ covered | `6905450ae15d8d3a` |
| **`ALG-XP-08`** | FAQHub Client-Side Debounced Q&A Search & Ranking<br/>جستجو و رتبه‌بندی بهینه پرسش و پاسخ در کلاینت وب | [`faqhub-web/src/components/SearchComponent.tsx#L26-L275`](https://github.com/WORLD-OF-METARANG/faqhub-web/blob/main/src/components/SearchComponent.tsx#L26-L275) | `TypeScript` | `O(Q)` / `O(Q)` | 🔓 Tracked | ✅ covered | `d2020c6e8db9e067` |

## Mathematical & Logical Invariants

### `ALG-XP-01` — Meritocracy Ledger: Multi-Author Proportional Split, +20% Supervisor Credit & Flat Profiles
- **Source:** [`task-hub/scripts/rebuild_ledgers.py#L79-L101`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/scripts/rebuild_ledgers.py#L79-L101) (`filter_verified_appeals_for_owner`)
- **SHA-256 AST Fingerprint:** `d53ec30a704c25361205d32ff1732a4837b8e91d49e363a1f48ea904211a3496`
- **Test Coverage:** `covered` (`tests/test_accountability_appeals.py`, `tests/test_mfl_blame_calibration.py`, `tests/test_mr_deep_historical_tasks_41repos.py`, `tests/test_mr_gov_dynamic_n_01.py`, `tests/test_mr_gov_ops_harden_01.py`)
- **Invariant:** Maintains strict 1-account-1-profile flat files under contributors/profiles/ with Evolves-From: HT-* lineage.
- **Invariant:** Awards +20% defect-free supervisor review credit and splits multi-author PR XP proportionally.

### `ALG-XP-02` — 75% Self-Remediated Penalty Forgiveness & Regression Verification Engine
- **Source:** [`task-hub/worker/src/self-remediation.js#L52-L75`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/worker/src/self-remediation.js#L52-L75) (`didCiCheckRunsPass`)
- **SHA-256 AST Fingerprint:** `426869fcd8e1f1c79668ec8ca4121e1351446d69965c65de12d7f816ba7b9ed1`
- **Test Coverage:** `covered` (`worker/tests/self-remediation.test.mjs`)
- **Invariant:** Grants 75% penalty forgiveness strictly when the original author merges a CI-green PR containing a regression test.
- **Invariant:** Deduplicates superseded cancelled check runs before verifying CI pass state.

### `ALG-XP-03` — Owner-Authenticated Accountability Defense Appeal Verifier
- **Source:** [`task-hub/worker/src/accountability-appeals.js#L33-L48`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/worker/src/accountability-appeals.js#L33-L48) (`isAccountabilityAppealIssue`)
- **SHA-256 AST Fingerprint:** `f37b9900024e4e3fee9d33360616434713c8912002acc22de422e293ddb8e076`
- **Test Coverage:** `covered` (`tests/test_accountability_appeals.py`, `worker/test/accountability-appeals.test.mjs`)
- **Invariant:** Only the verified incident owner (matching GitHub login / Citizen-ID) can submit or activate [APPEAL-DEFENSE].

### `ALG-XP-04` — Chronological Fault Escalation Multiplier (1.0x -> 1.5x -> 2.25x -> 3.5x)
- **Source:** [`task-hub/scripts/mfl_parallel_engine.py#L117-L124`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/scripts/mfl_parallel_engine.py#L117-L124) (`repeat_multiplier`)
- **SHA-256 AST Fingerprint:** `20bd2fd618419360256013376642d60f8fe80acd49834337251be6974dbed7c0`
- **Test Coverage:** `covered` (`tests/test_mfl_blame_calibration.py`, `tests/test_mr_gov_dynamic_n_01.py`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Escalates repeated defect penalties strictly monotonically along [1.0, 1.5, 2.25, 3.5] capped at 3.5x.

### `ALG-XP-05` — FAQHub Q&A Author Reputation & Bounty Scoring Ranker
- **Source:** [`faqhub-api/app/Http/Controllers/Api/AuthorController.php#L12-L12`](https://github.com/WORLD-OF-METARANG/faqhub-api/blob/main/app/Http/Controllers/Api/AuthorController.php#L12-L12) (`class AuthorController`)
- **SHA-256 AST Fingerprint:** `7f85255dfba5ad9db9b68c76005dbe45ee13dee34567636a44bb79dbce5bfa03`
- **Test Coverage:** `covered` (`tests/Concerns/InteractsWithAuthors.php`, `tests/Feature/Author/AuthorQuestionsTest.php`, `tests/Unit/Controllers/ControllerCoverageEdgeTest.php`)
- **Invariant:** Author leaderboard ranking aggregates published answers, accepted solutions, and verified votes.

### `ALG-XP-06` — Citizen Level Threshold & Dynasty Progression Service
- **Source:** [`core-microservices/services/levels-service/internal/service/level_service.go#L54-L91`](https://github.com/WORLD-OF-METARANG/core-microservices/blob/main/services/levels-service/internal/service/level_service.go#L54-L91) (`GetUserLevel`)
- **SHA-256 AST Fingerprint:** `62a32eaaf55c2bdae61679e1299331e4dbfcea49602b9b8d7e9813219085ac2a`
- **Test Coverage:** `covered` (`tests/auth-service/internal/handler/http_routes_batch_test.go`, `tests/auth-service/internal/handler/http_routes_coverage_test.go`, `tests/auth-service/internal/handler/http_server_and_gaps_test.go`, `tests/auth-service/internal/handler/http_server_live_routes_test.go`, `tests/auth-service/internal/handler/local_clients_test.go`)
- **Invariant:** Citizen level score and PSC conversion rate remain consistent with canonical level tiers.

### `ALG-XP-07` — Dynasty Creation, Membership & Permission Governance Engine
- **Source:** [`core-microservices/services/dynasty-service/internal/service/dynasty_service.go#L43-L87`](https://github.com/WORLD-OF-METARANG/core-microservices/blob/main/services/dynasty-service/internal/service/dynasty_service.go#L43-L87) (`CreateDynasty`)
- **SHA-256 AST Fingerprint:** `6905450ae15d8d3a54e8891f88813b1bd58175c8278f2e0525222c183f668a8e`
- **Test Coverage:** `covered` (`tests/dynasty-service/internal/handler/dynasty_handler_test.go`, `tests/dynasty-service/internal/handler/http_dynasty_handler_test.go`, `tests/dynasty-service/internal/policy/dynasty_policy_test.go`, `tests/dynasty-service/internal/repository/dynasty_repository_test.go`, `tests/dynasty-service/internal/service/dynasty_service_gaps_test.go`)
- **Invariant:** Enforces single active dynasty ownership per citizen and validates property eligibility before creation.

### `ALG-XP-08` — FAQHub Client-Side Debounced Q&A Search & Ranking
- **Source:** [`faqhub-web/src/components/SearchComponent.tsx#L26-L275`](https://github.com/WORLD-OF-METARANG/faqhub-web/blob/main/src/components/SearchComponent.tsx#L26-L275) (`SearchComponent`)
- **SHA-256 AST Fingerprint:** `d2020c6e8db9e067523700c904ccf5db77ceee4e3dfa425baebaf34098d519af`
- **Test Coverage:** `covered` (`core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Debounces keystrokes to bound API fan-out while preserving deterministic relevance order.
