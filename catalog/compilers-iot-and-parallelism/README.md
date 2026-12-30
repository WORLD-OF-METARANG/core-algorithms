# MFL Compilers, IoT Framing, Contract Parity & Parallel Scheduling (`compilers-iot-and-parallelism`)

<div dir="rtl"><strong>کامپایلر MFL، فریم‌بندی اینترنت اشیا و زمان‌بندی موازی</strong> — رده تخصصی الگوریتم‌های استخراج‌شده از مخازن فعال سازمان <code>WORLD-OF-METARANG</code></div>

> **Verified At (UTC):** `2026-12-30T11:10:13Z` · **Algorithms in Category:** `10` · **Registry:** [`../algorithms-registry.json`](../algorithms-registry.json)

| Algo ID | Title (EN / FA) | Repo & Permalink | Lang | Complexity (T / S) | Lock | Test Coverage | SHA-256 AST Fingerprint |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`ALG-MFL-01`** | MFL1 Binary Presence Wire Framing & CRC16-CCITT Checksum<br/>فریم‌بندی باینری حضور MFL1 و بررسی خطای CRC16-CCITT | [`multiverse-foundation/src/mflc/engine.py#L27-L48`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/engine.py#L27-L48) | `Python` | `O(N)` / `O(N)` | 🔒 Locked | ✅ covered | `0a0be6d8307ea89f` |
| **`ALG-MFL-02`** | 4-Tier IoT Synthesizer: Zero-Malloc C99, Static Ring-Buffer & Transport Downgrade<br/>سنتزکننده ۴ لایه IoT: کد C99 بدون malloc، بافر حلقوی ایستا و تنزل پروتکل | [`multiverse-foundation/src/mflc/synthesizer.py#L119-L129`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/synthesizer.py#L119-L129) | `Python` | `O(E)` / `O(E)` | 🔒 Locked | ✅ covered | `ada9b2e63d71bca4` |
| **`ALG-MFL-03`** | Declarative .mfl Grammar Parser & Canonical IR Validator<br/>پارسر گرامر اعلانی .mfl و اعتبارسنج IR استاندارد | [`multiverse-foundation/src/mflc/parser.py#L89-L164`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/parser.py#L89-L164) | `Python` | `O(L)` / `O(L)` | 🔒 Locked | ✅ covered | `999238ab3d53683e` |
| **`ALG-MFL-04`** | Cross-Repo MFL Commonality & Bottleneck Extraction Engine<br/>موتور استخراج اشتراکات و گلوگاه‌های میان‌مخزنی MFL | [`multiverse-foundation/src/mflc/commonality_analyzer.py#L64-L119`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/commonality_analyzer.py#L64-L119) | `Python` | `O(R * S)` / `O(S)` | 🔓 Tracked | ✅ covered | `5f352b9d038aefbb` |
| **`ALG-MFL-05`** | Technology-Weighted Parallel Pool Scheduler (w_k, R_eff)<br/>زمان‌بند استخر موازی با وزن فناوری (w_k و R_eff) | [`task-hub/scripts/mfl_parallel_engine.py#L94-L114`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/scripts/mfl_parallel_engine.py#L94-L114) | `Python` | `O(R log R)` / `O(R)` | 🔒 Locked | ✅ covered | `61acbc5de705bd94` |
| **`ALG-MFL-06`** | Quadratic 2 -> 4 -> 16 Bottleneck Repository Slicer<br/>برش‌زن درجه‌دوم ۲ -> ۴ -> ۱۶ برای مخازن گلوگاهی | [`task-hub/scripts/mfl_bottleneck_slicer.py#L47-L92`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/scripts/mfl_bottleneck_slicer.py#L47-L92) | `Python` | `O(R log R)` / `O(R)` | 🔒 Locked | ✅ covered | `6dd752e35ea7be8e` |
| **`ALG-MFL-07`** | Deterministic 7-Locale i18n Dictionary Bundler & SHA-256 Parity Engine<br/>بسته‌بندی قطعی فرهنگ ۷ زبانه i18n با اثرانگشت SHA-256 | [`i18n-engine/scripts/sync-i18n-keys.mjs#L19-L21`](https://github.com/WORLD-OF-METARANG/i18n-engine/blob/main/scripts/sync-i18n-keys.mjs#L19-L21) | `JavaScript` | `O(K * L)` / `O(K * L)` | 🔒 Locked | ✅ covered | `60d66e21fd54accb` |
| **`ALG-MFL-08`** | Cross-Repo Protobuf, OpenAPI, ABI & i18n Contract Parity Validator<br/>اعتبارسنج هم‌ترازی قراردادهای Protobuf، OpenAPI، ABI و i18n | [`shared-contracts/scripts/validate_contracts.py#L100-L107`](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/scripts/validate_contracts.py#L100-L107) | `Python` | `O(C)` / `O(C)` | 🔒 Locked | ✅ covered | `95b16c662d0b815c` |
| **`ALG-MFL-09`** | Shared-SDK Contract Codegen & Parity Synchronizer<br/>همگام‌ساز قراردادهای مشترک در پکیج shared-sdk | [`shared-sdk/scripts/sync-contracts.mjs#L7-L19`](https://github.com/WORLD-OF-METARANG/shared-sdk/blob/main/scripts/sync-contracts.mjs#L7-L19) | `JavaScript` | `O(C)` / `O(C)` | 🔒 Locked | ✅ covered | `6fa75fe7899449a1` |
| **`ALG-MFL-10`** | CI Cross-Repo Contract Diff & Consumer Impact Analyzer<br/>تحلیلگر تفاوت قراردادهای میان‌مخزنی در CI | [`ci-actions/scripts/cross_repo_contract_arbiter.py#L374-L522`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/cross_repo_contract_arbiter.py#L374-L522) | `Python` | `O(F * C)` / `O(C)` | 🔒 Locked | ✅ covered | `e433b883d8dfc254` |

## Mathematical & Logical Invariants

### `ALG-MFL-01` — MFL1 Binary Presence Wire Framing & CRC16-CCITT Checksum
- **Source:** [`multiverse-foundation/src/mflc/engine.py#L27-L48`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/engine.py#L27-L48) (`encode_binary_frame`)
- **SHA-256 AST Fingerprint:** `0a0be6d8307ea89f80819ef47bdae6c80c98768f81e46ca062fbf76d2d427d20`
- **Test Coverage:** `covered` (`tests/test_mflc_core.py`, `tests/test_mflc_synthesizer_and_commonality.py`)
- **Invariant:** Every MFL1 wire frame begins with magic header b'MFL1' and terminates with verified CRC16-CCITT (poly 0x1021, init 0xFFFF).
- **Invariant:** PresenceEngine stays stateless with ephemeral evaporation on !leave.

### `ALG-MFL-02` — 4-Tier IoT Synthesizer: Zero-Malloc C99, Static Ring-Buffer & Transport Downgrade
- **Source:** [`multiverse-foundation/src/mflc/synthesizer.py#L119-L129`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/synthesizer.py#L119-L129) (`_emit_tier2_gateway`)
- **SHA-256 AST Fingerprint:** `ada9b2e63d71bca4b691cf3d24bf83a48e593be7c784ea7455960e5d973403c1`
- **Test Coverage:** `covered` (`tests/test_mflc_synthesizer_and_commonality.py`)
- **Invariant:** Tier-1 MCU output contains zero dynamic heap allocation (no malloc/calloc/free).
- **Invariant:** Tier-2 POSIX gateway uses fixed-capacity ring-buffer store-and-forward; Tier-3 negotiates HTTP/3 -> WS -> SSE -> polling.

### `ALG-MFL-03` — Declarative .mfl Grammar Parser & Canonical IR Validator
- **Source:** [`multiverse-foundation/src/mflc/parser.py#L89-L164`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/parser.py#L89-L164) (`parse_mfl`)
- **SHA-256 AST Fingerprint:** `999238ab3d53683effa286c84fca09c9d701a964f278a19483cfb231658ee95e`
- **Test Coverage:** `covered` (`tests/test_mflc_core.py`, `tests/test_mflc_synthesizer_and_commonality.py`)
- **Invariant:** Deterministic single-pass parser rejecting malformed signals (!enter/!pulse/!shift/!leave) with exact line diagnostics.

### `ALG-MFL-04` — Cross-Repo MFL Commonality & Bottleneck Extraction Engine
- **Source:** [`multiverse-foundation/src/mflc/commonality_analyzer.py#L64-L119`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/commonality_analyzer.py#L64-L119) (`extract_repo_commonality`)
- **SHA-256 AST Fingerprint:** `5f352b9d038aefbb4e9dec7f5e7bcf77b81ba26b38f349468bf97d358bec79c8`
- **Test Coverage:** `covered` (`tests/test_mflc_synthesizer_and_commonality.py`)
- **Invariant:** Computes deterministic bottleneck scores and .mfl commonality bundles across all active repositories.

### `ALG-MFL-05` — Technology-Weighted Parallel Pool Scheduler (w_k, R_eff)
- **Source:** [`task-hub/scripts/mfl_parallel_engine.py#L94-L114`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/scripts/mfl_parallel_engine.py#L94-L114) (`classify_tech_cluster`)
- **SHA-256 AST Fingerprint:** `61acbc5de705bd94d43b9b553a151f0d24508c4b3a879d0b06efbbad65ef7c05`
- **Test Coverage:** `covered` (`tests/test_mfl_blame_calibration.py`, `tests/test_mr_gov_dynamic_n_01.py`)
- **Invariant:** Balances parallel task throughput using technology-cluster weights w_k and effective concurrency factor R_eff.

### `ALG-MFL-06` — Quadratic 2 -> 4 -> 16 Bottleneck Repository Slicer
- **Source:** [`task-hub/scripts/mfl_bottleneck_slicer.py#L47-L92`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/scripts/mfl_bottleneck_slicer.py#L47-L92) (`score_repo_bottleneck`)
- **SHA-256 AST Fingerprint:** `6dd752e35ea7be8ea900c38df6a2fd26268dbd64d1f166c1af0579a9c0b67703`
- **Test Coverage:** `covered` (`tests/test_mfl_cascade_and_repo041.py`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Slices high-defect / high-symbol bottleneck repositories into parallel independent execution shards along 2 -> 4 -> 16 progression.

### `ALG-MFL-07` — Deterministic 7-Locale i18n Dictionary Bundler & SHA-256 Parity Engine
- **Source:** [`i18n-engine/scripts/sync-i18n-keys.mjs#L19-L21`](https://github.com/WORLD-OF-METARANG/i18n-engine/blob/main/scripts/sync-i18n-keys.mjs#L19-L21) (`sha256Hex`)
- **SHA-256 AST Fingerprint:** `60d66e21fd54accb9a2da099613708d3f022d9f0bf46bf347b53c03fabd7b013`
- **Test Coverage:** `covered` (`tests/i18n-parity.test.mjs`, `tests/workflow-ci.test.mjs`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Guarantees 100% key-count parity across all 7 locales (en, fa, ar, ru, zh, tr, ja) with byte-identical bundle_sha256.

### `ALG-MFL-08` — Cross-Repo Protobuf, OpenAPI, ABI & i18n Contract Parity Validator
- **Source:** [`shared-contracts/scripts/validate_contracts.py#L100-L107`](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/scripts/validate_contracts.py#L100-L107) (`main`)
- **SHA-256 AST Fingerprint:** `95b16c662d0b815c272ba9a82a76206e903d4e4be1ba193ac33ca34d8d67dc04`
- **Test Coverage:** `covered` (`tests/test_contracts_gate.py`, `tests/test_workflow_ci.py`)
- **Invariant:** Verifies zero contract drift between canonical proto/ABI/i18n sources and downstream SDK consumers.

### `ALG-MFL-09` — Shared-SDK Contract Codegen & Parity Synchronizer
- **Source:** [`shared-sdk/scripts/sync-contracts.mjs#L7-L19`](https://github.com/WORLD-OF-METARANG/shared-sdk/blob/main/scripts/sync-contracts.mjs#L7-L19) (`abiIndexFp`)
- **SHA-256 AST Fingerprint:** `6fa75fe7899449a137e1b9fd0d4227d6fad106a15bd0d6c008a731e3c006cf3b`
- **Test Coverage:** `covered` (`tests/sdk.test.mjs`, `tests/workflow-ci.test.mjs`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Synchronizes canonical ABIs, auth types, and i18n manifests into typed ESM subpaths without drift.

### `ALG-MFL-10` — CI Cross-Repo Contract Diff & Consumer Impact Analyzer
- **Source:** [`ci-actions/scripts/cross_repo_contract_arbiter.py#L374-L522`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/cross_repo_contract_arbiter.py#L374-L522) (`evaluate_consumer_arbiters`)
- **SHA-256 AST Fingerprint:** `e433b883d8dfc2544438ac1b4a50aa5837721056a9f001f93449cb72f5d90d6b`
- **Test Coverage:** `covered` (`tests/test_constitution_arbiter_parity.py`)
- **Invariant:** Detects breaking REST/DTO/Proto/ABI/Header removals and maps them to affected downstream consumer repos.
