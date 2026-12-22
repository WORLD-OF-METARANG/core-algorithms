<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / core-algorithms" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/core-algorithms" />
  <meta itemprop="programmingLanguage" content="Markdown Algorithmic Specifications, GitHub Actions YAML, YAML Issue Forms" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ja-JP" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**公式言語 (7/7):** [English](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ja.md)
> **アーキテクチャ役割 (`architecture-topology` · `REPO-005`):** Metarang オープンソースメタバースの公式数理仕様・共謀耐性セキュリティ証明および8領域アルゴリズムレジストリ（`ALG-01` トークノミクス〜`ALG-08` 空間3D、`Had-e-Tasar` を含む）。
<!-- METARANG-7LANG-HEADER-END -->

# Metarang オープンソースメタバース / `core-algorithms` (`REPO-005`)

**`WORLD-OF-METARANG/core-algorithms`** (`REPO-005` / 運用エイリアス `REPO-015`) は、**Metarang オープンソースメタバース** の **8大アルゴリズム領域**（`ALG-01` トークノミクス、`ALG-02` 不動産・VOD 価格算定、`ALG-03` ガバナンスおよび `Had-e-Tasar`、`ALG-04` 13段階市民レベル、`ALG-05` 家族王朝・未成年制御、`ALG-06` AI/NPC 自動化、`ALG-07` セキュリティ・コンプライアンス、`ALG-08` 空間・3D エコシステム）を規定する `Tier-1-Mission-Critical` 層の数理仕様・数値精度基準・共謀耐性検証レジストリであり、**タイムトンネル統合認証 (Time-Tunnel SSO)**、**`ci-actions@v2` 4段階ゼロオーバーライド品質ゲート**、**XP貢献台帳および国際エンジニア実績** の下で `dao-governance` および `core-microservices` を支えます。

---

## 1. アーキテクチャ役割および 4D ガバナンス分類体系

以下のすべての指標は、ベースラインコミット `126e54228b8edb656e26012802c41fe26980580c` (`origin/main`) および `code-graph/snapshots/repos/core-algorithms.symbols.json` から直接検証されています。

| ガバナンス次元 | ソースコード検証済みの値 (Ground-Truth) | 根拠ソース |
| :--- | :--- | :--- |
| **リポジトリ ID・スラッグ** | `REPO-005` / alias `REPO-015` · `WORLD-OF-METARANG/core-algorithms` | `audit-engine/catalog/index-40-repos.json` |
| **次元 1 — 科学ブランチ** | `architecture-topology` | `catalog/index-40-repos.json` |
| **次元 2 — 実行プレーン** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **次元 3 — 重要度ティア** | `Tier-1-Mission-Critical` | `catalog/index-40-repos.json` |
| **次元 4 — 監査バージョン・準備度スコア** | `AUDIT-v2026.12.19-R3` · **`88%`** | `audit-engine` |
| **ベースライン Commit SHA (`main`)** | `126e54228b8edb656e26012802c41fe26980580c` | `git rev-parse origin/main` |
| **ライセンス・コード所有者** | `AGPL-3.0-only (LICENSE file missing on origin/main — finding SEC-CA-04)` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **コードベース規模** | **15** files (`0` `.pyc`) · **58** src/wf LOC (`58` total code LOC) | AST scan (`origin/main`) |
| **自動テストスイート** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import pathlib; dirs=[f'0{i}-' for i in range(1,9)]; found=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(n.startswith(d) for n in found) for d in dirs); print('8 ALG domains OK')"` |
| **インデックス済み AST・契約シンボル数** | **1** symbols / services / workflows / schemas | `code-graph/snapshots/repos/core-algorithms.symbols.json` |
| **アトミックロック連携ピア** | `core-microservices`, `dao-governance`, `token-psc`, `token-psd`, `contracts-citizen-levels`, `world-3d-server` | `repo-topology/topology/edges.json` |

---

## 2. リポジトリ間アーキテクチャおよび実行フロー

以下の `mermaid` 図は、`origin/main` の実ソースファイルおよび `repo-topology/topology/edges.json` に基づくランタイム・契約・ガバナンス依存関係を示します。

### 2.1 リポジトリ間トポロジ・影響範囲フローチャート

```mermaid
flowchart LR
    subgraph Spec["core-algorithms (Tier-1 · REPO-005 / Alias REPO-015)"]
        TPL[".github/ISSUE_TEMPLATE/\nalgorithm-spec.yml"]
        D14["ALG-01 Tokenomics · ALG-02 VOD\nALG-03 Had-e-Tasar · ALG-04 13 Levels"]
        D58["ALG-05 Dynasty · ALG-06 AI/NPC\nALG-07 Security · ALG-08 Spatial 3D"]
    end

    subgraph Gov["Constitutional Governance"]
        DAO["dao-governance\n(Public Decision RFCs)"]
        HUB["task-hub\n(MR-ALN-01-ALGO)"]
        CI["ci-actions@v2"]
    end

    subgraph Runtime["Execution Consumers"]
        GO["core-microservices (Go 1.26)"]
        SOL["token-psc · token-psd\ncontracts-citizen-levels"]
        W3D["world-3d-server & ai-npc-engine"]
    end

    TPL --> D14
    TPL --> D58
    D14 --> DAO --> HUB
    D58 --> HUB
    HUB --> CI
    D14 -.->|"Fixed-Point Vectors"| GO
    D14 -.->|"Solidity 0.8.24 Invariants"| SOL
    D58 -.->|"Spatial / NPC Rules"| W3D
```

### 2.2 エンドツーエンド運用シーケンス図

```mermaid
sequenceDiagram
    autonumber
    participant Author as Algorithm Researcher
    participant CA as core-algorithms (ALG-01..ALG-08)
    participant DAO as dao-governance (Had-e-Tasar / RFC)
    participant Hub as task-hub (EP-ALN-00 / MR-ALN-01-ALGO)
    participant Impl as Go / Solidity / Unity Consumers

    Author->>CA: Submit Algorithm Spec (Inputs, Math, Edge Cases, Anti-Collusion)
    CA->>DAO: Deliberate breaking economic or governance formulas
    DAO-->>Hub: Approved ADR -> spawn implementation tasks
    Author->>CA: Open PR with formal spec + golden deterministic vectors
    CA->>CA: Pass ci-actions@v2 (governance, auto-ci, security-gate, ai-spec-gate)
    CA-->>Impl: Publish canonical equations & golden vectors for cross-stack parity
```

---

## 3. コードベース解剖およびエクスポートシンボル完全一覧

`origin/main` (`126e54228b8e`) 上のすべての本番モジュール、YAML ワークフロー、Protobuf サービス、JSON Schema を以下に網羅し、`code-graph/snapshots/repos/core-algorithms.symbols.json` に同期しています。

| ファイルパス | 行数 (LOC) | 種別 | エクスポートシンボル / サービス / スキーマ |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |

### 3.1 インデックス済みシンボル完全リファレンス（全 `1` 件）

| シンボル名 | 種別 | ソースファイル・行番号 | シグネチャ / 詳細 |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |

---

## 4. 契約・スキーマ・ABI 検証マトリクスと統合スニペット

`stage2-arch` (`AUDIT-v2026.12.19-R3`) において検証されたリポジトリ間契約整合性、SHA-256 ダイジェスト、スキーマ不変条件、および実行可能な検証コマンド。

| 検証済み契約プロパティ / 不変条件 | ソースコード検証済みの値 |
| :--- | :--- |
| `algorithm_domains_defined` | `8` |
| `domain_slugs` | `["01-tokenomics-economy", "02-real-estate-vod", "03-governance-had-e-tasar", "04-citizen-levels-reputation", "05-family-dynasty-minors", "06-ai-npc-automation", "07-security-compliance", "08-spatial-3d-ecosystem"]` |
| `executable_reference_implementations_on_main` | `0` |
| `deterministic_property_tests_on_main` | `0` |
| `had_e_tasar_formal_spec_present` | `False` |
| `fixed_point_or_bigint_spec_present` | `False` |
| `open_pr_in_flight` | `PR #3 (12 files, +1982 LOC: TypeScript drafts for ALG-02, ALG-04, ALG-05)` |
| `missing_constitutional_files` | `["LICENSE", "AGENTS.md", "GEMINI.md", "metarang.dna.json", ".gitattributes"]` |
| `workflow_trigger_defect` | `.github/workflows/metarang-core.yml omits 'issues' trigger while defining issue-guard job` |

### 4.1 標準検証および統合スニペット

```bash
# Verify all 8 mandatory algorithmic domain directories (ALG-01..ALG-08) exist
python3 -c "import pathlib; req=[f'0{i}-' for i in range(1,9)]; dirs=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(d.startswith(r) for d in dirs) for r in req); print('8/8 ALG domains verified:', sorted([d for d in dirs if d[:2].isdigit()]))"

# Verify LF line endings across all specification files
! grep -rU $'\r' 0*-*/ README.md docs/i18n/ .github/
```

---

## 5. 正確なインストール・同期・ビルド・テストコマンド

コミットまたは Pull Request 作成前に以下の検証済みローカルコマンドを実行してください。すべてのファイルは `LF` 改行のみを使用し、未追跡の `.pyc` を残さないでください。

```bash
# 1. Clone repository
git clone https://github.com/WORLD-OF-METARANG/core-algorithms.git
cd core-algorithms

# 2. Validate 8-domain layout & YAML issue templates
python3 -c "import pathlib; dirs=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir() and p.name[:2].isdigit()]; assert len(dirs)==8, dirs; print('Verified 8 domains:', sorted(dirs))"

# 3. Check in-flight TypeScript implementation PRs before proposing new ALG specs
gh pr list -R WORLD-OF-METARANG/core-algorithms --state open
```

---

## 6. 環境変数およびランタイム構成マトリクス

`.env` ファイル、秘密鍵、Webhook シークレットを絶対にコミットしないでください。機密情報は `wrangler secret put` または GitHub Actions Secrets のみで設定します。

| 変数 / バインディング | スコープ | 必須 | 用途およびセキュリティ制約 |
| :--- | :--- | :---: | :--- |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` via `.github/workflows/metarang-core.yml`. |
| Runtime secrets | None on `origin/main` | No | Declarative Markdown specification repository; no runtime credentials or external endpoints on `main`. |

---

## 7. `ci-actions@v2` 4段階ゼロオーバーライド品質ゲートと現行監査所見

すべての Pull Request は `WORLD-OF-METARANG/ci-actions@v2` の4つの必須ゲート（`governance`、`auto-ci`、`security-gate`、`ai-spec-gate`）によって統制され、DCO (`git commit -s`)、Conventional Commits、`Citizen-ID`、40文字 Commit SHA 固定、LF 改行、SHA-256 ハッシュ、インライン除外禁止を強制します。

| ゲート層 | 呼び出しワークフロー | 強制検証範囲 |
| :--- | :--- | :--- |
| **層 1 — ガバナンス (Governance)** | `reusable-pr-governance.yml@v2` | Conventional Commit タイトル、`Citizen-ID` (`HM-*`)、DCO `Signed-off-by`、`Task-UID`、`task-hub` サブイシュー連携の検証。 |
| **層 2 — 自動 CI (Auto-CI)** | `reusable-auto-ci.yml@v2` | スタック自動判定（Python / Node.js / Go / Solidity / JSON / YAML）、単体テストおよび JSON/スキーマ構文検証。 |
| **層 3 — セキュリティゲート (Security Gate)** | `reusable-security-gate.yml@v2` | Gitleaks 機密検出、Semgrep SAST（SHA-256 必須・インライン除外禁止）、Trivy 依存脆弱性スキャン、AI Redteam 監査。 |
| **層 4 — AI 仕様ハードゲート** | `reusable-ai-spec-gate.yml@v2` | 直列キュー（`needs: [governance, security-gate]`）によるサブイシュー受入基準に対する Gemini アーキテクチャ準拠監査。 |

### 7.1 確認済みセキュリティ・契約ドリフト・CI 所見 (`AUDIT-v2026.12.19-R3`)

| 所見 ID | 深刻度 | ソース箇所 | フォレンジック所見 |
| :--- | :---: | :--- | :--- |
| **SEC-CA-01** | **HIGH** | `01-tokenomics-economy/README.md .. 08-spatial-3d-ecosystem/README.md` | All 8 domain folders on `origin/main` hold only 3-line Persian stubs with zero formal equations, zero BigInt / fixed-point numerical precision bounds (critical to prevent IEEE-754 rounding drift in PSC/PSD tokenomics and VOD pricing), and zero asymptotic complexity (`Big-O`) proofs. |
| **SEC-CA-02** | **HIGH** | `03-governance-had-e-tasar/README.md & 08-spatial-3d-ecosystem/README.md` | The flagship `Had-e-Tasar` (Threshold of Influence) governance algorithm and 3D spatial/alliance algorithms lack formal anti-collusion, Sybil-resistance, quorum/veto convergence, and deterministic tie-breaking specifications required before on-chain `dao-governance` or Go backend implementation. |
| **SEC-CA-03** | **HIGH** | `.github/workflows/metarang-core.yml:6-58` | `on:` omits `issues: types: [opened, reopened]`, leaving the declared `issue-guard` job unreachable (contradicting bug-only-locked governance); `ai-spec-gate` also runs with `needs: [governance]` only (missing `security-gate`), risking Gemini 429 collisions. |
| **SEC-CA-04** | **MEDIUM** | `Repository root (missing LICENSE, .gitattributes, AGENTS.md, GEMINI.md, metarang.dna.json)` | Constitutional `GNU AGPL-3.0` `LICENSE`, LF-enforcing `.gitattributes`, `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json` are all absent from `origin/main`, and zero automated test suite exists to verify deterministic reference vectors. |
| **SEC-CA-05** | **MEDIUM** | `E2E_HEALTHCHECK.md & catalog ID aliasing` | Scratch probe artifact `E2E_HEALTHCHECK.md` (`2026-12-09T17:21:08Z`) remains committed on `origin/main`; catalog ID `REPO-005` aliases operational ID `REPO-015` across tracking sheets. |

---

## 8. `task-hub` イシュー優先ワークフロー、XP 付与および5大ガバナンス保管庫

`main` ブランチへの直接コミットは禁止されています。すべての変更は `WORLD-OF-METARANG/task-hub` の承認済みタスクから開始し、ブランチ push 前にサブイシューを紐付け、マージ後に認証済み XP を **XP貢献台帳および国際エンジニア実績** へ自動計上します。

1. ブランチを push する**前**にリポジトリのサブイシューを作成・確認し、担当者を割り当て、GitHub Sub-Issues API で `WORLD-OF-METARANG/task-hub` の親エピックに紐付けます。
2. 専用ブランチ（`feat/...` または `fix/...`）で実装し、`.pyc` を残さずローカルテストを実行し、LF 改行のみであることを確認します。
3. すべてのコミットに `git commit -s` (DCO) と `(TASK-UID)` 付き Conventional Commits を適用し、PR 本文に `Task-UID`、`Citizen-ID`、`Closes WORLD-OF-METARANG/core-algorithms#<issue>` を明記します。
4. 4つすべての `ci-actions@v2` ゲートを `0 fail`・`0 pending` で通過させ、認証済み XP（`S_final = S_task × Q_exec`）を **XP貢献台帳および国際エンジニア実績** へ自動計上します。

### 8.1 `task-hub` 優先改善ロードマップ

| 優先度 | 提案 Task-UID | 親エピック | 成果物および受入基準 | 期待効果 |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-CA-01-HAD-E-TASAR-FORMAL-SPEC` | `MR-ALN-01-ALGO` | Publish formal mathematical specification, anti-collusion threat model, `Big-O` complexity bounds, and deterministic golden vectors for `ALG-03` (`Had-e-Tasar`) and `ALG-01` (PSC/PSD tokenomics). | Unblocks verifiable DAO governance and tokenomics implementation. |
| **P0** | `MR-CA-02-FIXED-POINT-DETERMINISM-HARNESS` | `MR-ALN-01-ALGO` | Establish canonical 18-decimal `BigInt`/fixed-point arithmetic standard and cross-language golden-vector test runner (`tests/`) guaranteeing bit-exact parity across Go, Solidity, and TypeScript. | Prevents IEEE-754 floating-point drift and rounding exploits. |
| **P1** | `MR-CA-03-MERGE-PR3-WITH-CI-GATES` | `MR-ALN-01-ALGO` | Audit and harden open PR `#3` (`ALG-02/04/05` TypeScript algorithms), strip unversioned binary `.xlsx` blobs in favor of deterministic JSON/CSV fixtures, and add full unit tests. | Promotes first 3 executable reference algorithms to `main`. |
| **P1** | `MR-CA-04-FIX-WORKFLOW-AND-LICENSE` | `MR-INFRA-03-CI` | Add `GNU AGPL-3.0` `LICENSE`, `.gitattributes`, `AGENTS.md`, `metarang.dna.json`, add `issues:` trigger and `security-gate` dependency to `metarang-core.yml`. | Brings repository into 100% constitutional compliance. |
| **P2** | `MR-CA-05-CLEAN-HEALTHCHECK-AND-SPATIAL` | `MR-ALN-01-ALGO` | Remove stale `E2E_HEALTHCHECK.md` and publish `ALG-06`/`ALG-07`/`ALG-08` spatial VOD and alliance territory complexity proofs. | Completes 8/8 domain specification parity. |

### 8.2 5大ガバナンス保管庫 同期アーカイブ

| ガバナンス保管庫 | リポジトリおよびブランチ | 同期アーカイブパス |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/core-algorithms/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/core-algorithms.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/core-algorithms.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/core-algorithms-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/core-algorithms.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## ライブ・ガバナンス、リポジトリ間トポロジー＆マスターシート・グラフ

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **標準ロールとアーキテクチャ層:** `core-algorithms` · `core` / `algorithmic-specifications` (`ci_profile: spec-markdown`) — AST-fingerprinted core domain algorithms registry with BigInt WAD/PPM specs | رجیستری الگوریتم‌های هسته با اثرانگشت AST و مشخصات ممیز ثابت متارنگ
- **GOV-STAGE-11 デリバリー経路:** 標準ガバナンス保護 `PR -> main` (`dokploy_stage_enabled: false`)
- **ガバナンス制御プレーン:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [リビング憲法 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上流プロバイダー:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **下流コンシューマー（`LOCKSTEP` ピア）:** なし（独立ノード）
- **登録済みコアアルゴリズム（`GOV-ALGO-10`）:** [`ALG-AI-10`](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/scripts/extract_org_algorithms.py#L78-L80) (compute_ast_fingerprint) · [中央レジストリ](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **ライブ 10 タブ Master Google Sheet（公開コメント権限ディープリンク）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
