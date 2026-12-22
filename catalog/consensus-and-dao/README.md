# Consensus, Had-e-Tasar DAO & Multi-Arbiter Governance (`consensus-and-dao`)

<div dir="rtl"><strong>اجماع، دائوی حد تأثیر و شورای داوری چندگانه</strong> — رده تخصصی الگوریتم‌های استخراج‌شده از مخازن فعال سازمان <code>WORLD-OF-METARANG</code></div>

> **Verified At (UTC):** `2026-12-22T09:31:59Z` · **Algorithms in Category:** `7` · **Registry:** [`../algorithms-registry.json`](../algorithms-registry.json)

| Algo ID | Title (EN / FA) | Repo & Permalink | Lang | Complexity (T / S) | Lock | Test Coverage | SHA-256 AST Fingerprint |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`ALG-DAO-01`** | Had-e-Tasar 13-Tier Intrinsic Influence Recharge & Progressive Vote Decay<br/>بازشارژ ظرفیت ذاتی ۱۳ سطحی حد تأثیر و میرایی تصاعدی رأی | [`dao-governance/workers/index.ts#L162-L181`](https://github.com/WORLD-OF-METARANG/dao-governance/blob/main/workers/index.ts#L162-L181) | `TypeScript` | `O(1)` / `O(1)` | 🔒 Locked | 🔴 uncovered | `c7c03d17f8d5f906` |
| **`ALG-DAO-02`** | DAO Anti-Collusion & Sybil Risk Evaluator<br/>ارزیاب ریسک تبانی و ضدسیبل دائو | [`dao-governance/workers/index.ts#L186-L221`](https://github.com/WORLD-OF-METARANG/dao-governance/blob/main/workers/index.ts#L186-L221) | `TypeScript` | `O(V)` / `O(V)` | 🔒 Locked | 🔴 uncovered | `7a100d9e279c087c` |
| **`ALG-DAO-03`** | On-Chain Citizen Level Progression & SBT Reward Minting<br/>ارتقای سطح شهروندی روی زنجیره و صدور کلید سطح SBT | [`contracts-citizen-levels/ProductionLevelSystem.sol#L69-L79`](https://github.com/WORLD-OF-METARANG/contracts-citizen-levels/blob/main/ProductionLevelSystem.sol#L69-L79) | `Solidity` | `O(1)` / `O(1)` | 🔒 Locked | 🟡 partial | `36ca40e0f8e5fcd2` |
| **`ALG-DAO-04`** | 5-Vault Arbitration Council & TH-04 Deterministic Priority-Lease Ranking (Worker)<br/>شورای ۵ داور حاکمیتی و صف اولویت‌دار قطعی TH-04 در ورکر | [`task-hub/worker/src/arbitration-council.js#L506-L604`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/worker/src/arbitration-council.js#L506-L604) | `JavaScript` | `O(P * F)` / `O(P + F)` | 🔒 Locked | ✅ covered | `e13f94b282275cee` |
| **`ALG-DAO-05`** | Cross-Repo Consumer Contract Arbiter & LOCKSTEP Parallel Merge Gate<br/>داور قرارداد مخازن مصرف‌کننده و گیت ادغام موازی LOCKSTEP | [`task-hub/worker/src/cross-repo-consumer-arbiter.js#L1-L80`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/worker/src/cross-repo-consumer-arbiter.js#L1-L80) | `JavaScript` | `O(F * C)` / `O(C)` | 🔒 Locked | ✅ covered | `e621e3e510f2d5f6` |
| **`ALG-DAO-06`** | CI Arbitration Quorum Gate, TH-04 Lease & CG-ALGO-01 Evaluator<br/>گیت داوری CI، اجاره اولویت‌دار TH-04 و ارزیاب CG-ALGO-01 | [`ci-actions/scripts/arbitration_quorum_gate.py#L506-L755`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/arbitration_quorum_gate.py#L506-L755) | `Python` | `O(P * F)` / `O(P + F)` | 🔒 Locked | ✅ covered | `4d16856f2c8a0389` |
| **`ALG-DAO-07`** | Organization-Wide Repository Standards & Branch Protection Reconciler<br/>تنظیم‌کننده استانداردهای مخازن و حفاظت شاخه در سطح سازمان | [`.github/scripts/configure_repo_standards.py#L39-L127`](https://github.com/WORLD-OF-METARANG/.github/blob/main/scripts/configure_repo_standards.py#L39-L127) | `Python` | `O(R)` / `O(R)` | 🔓 Tracked | ✅ covered | `58091a5971d3cb59` |

## Mathematical & Logical Invariants

### `ALG-DAO-01` — Had-e-Tasar 13-Tier Intrinsic Influence Recharge & Progressive Vote Decay
- **Source:** [`dao-governance/workers/index.ts#L162-L181`](https://github.com/WORLD-OF-METARANG/dao-governance/blob/main/workers/index.ts#L162-L181) (`computeProgressiveVoteImpact`)
- **SHA-256 AST Fingerprint:** `c7c03d17f8d5f9061736ede77bea6e9ff357bd6784e399045ecb7a5599c943cb`
- **Test Coverage:** `uncovered`
- **Invariant:** Effective vote power decays progressively with burn penalty to prevent whale dominance.
- **Invariant:** Citizen intrinsic recharge capacity is bounded deterministically by verified 13-tier citizenship level.

### `ALG-DAO-02` — DAO Anti-Collusion & Sybil Risk Evaluator
- **Source:** [`dao-governance/workers/index.ts#L186-L221`](https://github.com/WORLD-OF-METARANG/dao-governance/blob/main/workers/index.ts#L186-L221) (`evaluateCollusionRiskScore`)
- **SHA-256 AST Fingerprint:** `7a100d9e279c087cdba49d84e4eb8dfe69d1532f9698e1b0a2d10c987dc5e888`
- **Test Coverage:** `uncovered`
- **Invariant:** Collusion risk score stays within [0, 1] and flags coordinated cluster voting for quorum veto review.
- **Invariant:** Deterministic tie-breaking with zero floating-point non-determinism across isolates.

### `ALG-DAO-03` — On-Chain Citizen Level Progression & SBT Reward Minting
- **Source:** [`contracts-citizen-levels/ProductionLevelSystem.sol#L69-L79`](https://github.com/WORLD-OF-METARANG/contracts-citizen-levels/blob/main/ProductionLevelSystem.sol#L69-L79) (`advanceStep`)
- **SHA-256 AST Fingerprint:** `36ca40e0f8e5fcd2eb7184603237ee7ce60d89e78f5043ac83f12d5246ad2ae0`
- **Test Coverage:** `partial` (`mocks/test/citizenship-mocks.test.js`, `test/HadETasarEngine.CoreAndPlugins.test.js`, `test/PSDToken.test.js`)
- **Invariant:** Levels advance strictly monotonically (+1 step) with Ownable2Step governance protection.
- **Invariant:** Reward NFT minting is idempotent per (citizen, level) pair.

### `ALG-DAO-04` — 5-Vault Arbitration Council & TH-04 Deterministic Priority-Lease Ranking (Worker)
- **Source:** [`task-hub/worker/src/arbitration-council.js#L506-L604`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/worker/src/arbitration-council.js#L506-L604) (`resolveTh04PriorityLease`)
- **SHA-256 AST Fingerprint:** `e13f94b282275cee4f2eba88437f5ff51313ab0102784adea98c65e924adee78`
- **Test Coverage:** `covered` (`tests/test_constitution_arbiter_parity.py`, `worker/test/ae-mod-arbitration.test.mjs`, `worker/test/arbitration-chronological-bilingual.test.mjs`, `worker/test/media-dedup-and-regression-guard.test.mjs`, `worker/test/stage1-th04-and-consumer-arbiter.test.mjs`)
- **Invariant:** Exactly one LEASE_HOLDER per overlapping file group; zero symmetric TH-04 deadlocks.
- **Invariant:** Append-only chronological PR comments (0 PATCH edits on prior governance comments).

### `ALG-DAO-05` — Cross-Repo Consumer Contract Arbiter & LOCKSTEP Parallel Merge Gate
- **Source:** [`task-hub/worker/src/cross-repo-consumer-arbiter.js#L1-L80`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/worker/src/cross-repo-consumer-arbiter.js#L1-L80) (`evaluateConsumerContractArbiters`)
- **SHA-256 AST Fingerprint:** `e621e3e510f2d5f6be671c9285bbea49f0d4202a319f2f99eb744a91dc659e68`
- **Test Coverage:** `covered` (`tests/test_constitution_arbiter_parity.py`)
- **Invariant:** Breaking upstream REST/DTO/Proto/ABI/Header deltas require backward adapter or green LOCKSTEP companion PRs.
- **Invariant:** Idempotent [MR-SYNC-...] issue spawning per (upstream, consumer, PR).

### `ALG-DAO-06` — CI Arbitration Quorum Gate, TH-04 Lease & CG-ALGO-01 Evaluator
- **Source:** [`ci-actions/scripts/arbitration_quorum_gate.py#L506-L755`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/arbitration_quorum_gate.py#L506-L755) (`evaluate_arbitration_quorum`)
- **SHA-256 AST Fingerprint:** `4d16856f2c8a0389dbc00fb8deb331ef4cb21aa98c1bac3a72fa7ceb5ed43452`
- **Test Coverage:** `covered` (`tests/test_ae_mod_rules.py`, `tests/test_auth_contract_gate.py`, `tests/test_constitution_arbiter_parity.py`, `tests/test_stage1_th04_and_consumer_arbiter.py`, `tests/test_workflows_and_actions.py`)
- **Invariant:** Enforces 100% rule parity with task-hub Worker arbitration-council.js.
- **Invariant:** Vetoes uncovered invariant-locked algorithm edits under CG-ALGO-01.

### `ALG-DAO-07` — Organization-Wide Repository Standards & Branch Protection Reconciler
- **Source:** [`.github/scripts/configure_repo_standards.py#L39-L127`](https://github.com/WORLD-OF-METARANG/.github/blob/main/scripts/configure_repo_standards.py#L39-L127) (`configure_one`)
- **SHA-256 AST Fingerprint:** `58091a5971d3cb59dd4baac9d89d4236825dfd4855a9a179ef9051a21167a4b7`
- **Test Coverage:** `covered` (`tests/test_workflows_and_scripts.py`)
- **Invariant:** Applies uniform required status checks and branch protection across organization repositories.
