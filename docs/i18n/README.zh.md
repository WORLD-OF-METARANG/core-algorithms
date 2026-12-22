<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / core-algorithms" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/core-algorithms" />
  <meta itemprop="programmingLanguage" content="Markdown Algorithmic Specifications, GitHub Actions YAML, YAML Issue Forms" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="zh-CN" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**官方语言 (7/7):** [English](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ja.md)
> **架构职责 (`architecture-topology` · `REPO-005`):** Metarang 国际开源元宇宙的权威数学规范、防共谋安全证明及 8 大核心算法领域注册库（`ALG-01` 代币经济至 `ALG-08` 空间 3D，含 `Had-e-Tasar` 治理算法）。
<!-- METARANG-7LANG-HEADER-END -->

# Metarang 国际开源元宇宙 / `core-algorithms` (`REPO-005`)

**`WORLD-OF-METARANG/core-algorithms`** (`REPO-005` / 运营别名 `REPO-015`) 是 **Metarang 国际开源元宇宙** 的 `Tier-1-Mission-Critical` 级核心数学规范、数值精度标准与防共谋安全证明库，覆盖全部 **8 大算法领域**：`ALG-01` 代币经济、`ALG-02` 地产与 VOD 定价、`ALG-03` 治理与 `Had-e-Tasar`（影响力阈值）、`ALG-04` 13 级公民声誉、`ALG-05` 家族谱系与未成年人保护、`ALG-06` AI/NPC 自动化、`ALG-07` 安全与合规、`ALG-08` 空间与 3D 生态；在 **时间隧道统一身份认证 (Time-Tunnel SSO)**、**`ci-actions@v2` 四重零妥协质量门禁** 与 **XP 贡献积分账本与国际工程履历** 治理下，为 `dao-governance`、`core-microservices` 与智能合约提供权威数学基线。

---

## 1. 架构职责与 4D 治理分类体系

以下全部指标均直接基于基线提交 `126e54228b8edb656e26012802c41fe26980580c` (`origin/main`) 与 `code-graph/snapshots/repos/core-algorithms.symbols.json` 实测验证。

| 治理维度 | 源码实测基线值 (Ground-Truth) | 证据来源 |
| :--- | :--- | :--- |
| **仓库 ID 与标识** | `REPO-005` / alias `REPO-015` · `WORLD-OF-METARANG/core-algorithms` | `audit-engine/catalog/index-40-repos.json` |
| **维度 1 — 科学分支** | `architecture-topology` | `catalog/index-40-repos.json` |
| **维度 2 — 执行平面** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **维度 3 — 关键等级** | `Tier-1-Mission-Critical` | `catalog/index-40-repos.json` |
| **维度 4 — 审计版本与就绪度** | `AUDIT-v2026.12.19-R3` · **`88%`** | `audit-engine` |
| **基线提交 SHA (`main`)** | `126e54228b8edb656e26012802c41fe26980580c` | `git rev-parse origin/main` |
| **许可证与代码所有者** | `AGPL-3.0-only (LICENSE file missing on origin/main — finding SEC-CA-04)` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **代码库规模** | **15** files (`0` `.pyc`) · **58** src/wf LOC (`58` total code LOC) | AST scan (`origin/main`) |
| **自动化测试套件** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import pathlib; dirs=[f'0{i}-' for i in range(1,9)]; found=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(n.startswith(d) for n in found) for d in dirs); print('8 ALG domains OK')"` |
| **已索引 AST / 契约符号数** | **1** symbols / services / workflows / schemas | `code-graph/snapshots/repos/core-algorithms.symbols.json` |
| **原子锁联动对等仓库** | `core-microservices`, `dao-governance`, `token-psc`, `token-psd`, `contracts-citizen-levels`, `world-3d-server` | `repo-topology/topology/edges.json` |

---

## 2. 跨仓库架构拓扑与端到端执行流

以下 `mermaid` 图表完整映射基于 `origin/main` 真实源码与 `repo-topology/topology/edges.json` 验证的运行、契约与治理依赖。

### 2.1 跨仓库拓扑与爆炸半径流程图 (Flowchart)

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

### 2.2 端到端运行时序图 (Sequence Diagram)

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

## 3. 代码库解剖与完整导出符号清单

`origin/main` (`126e54228b8e`) 上的全部生产模块、工作流 YAML、Protobuf 服务与 JSON Schema 均已索引于下表并同步至 `code-graph/snapshots/repos/core-algorithms.symbols.json`。

| 文件路径 | 代码行数 (LOC) | 类型 | 导出符号 / 服务 / Schema |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |

### 3.1 完整索引符号参考（共 `1` 项）

| 符号名称 | 类型 | 源文件与行号 | 签名 / 说明 |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |

---

## 4. 契约、Schema、ABI 验证矩阵与集成示例

在 `stage2-arch` (`AUDIT-v2026.12.19-R3`) 阶段完成的跨仓库契约核验，涵盖权威 SHA-256 摘要、Schema 不变量及可执行验证脚本。

| 已验证契约属性 / 不变量 | 源码实测值 |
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

### 4.1 标准验证与集成命令片段

```bash
# Verify all 8 mandatory algorithmic domain directories (ALG-01..ALG-08) exist
python3 -c "import pathlib; req=[f'0{i}-' for i in range(1,9)]; dirs=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(d.startswith(r) for d in dirs) for r in req); print('8/8 ALG domains verified:', sorted([d for d in dirs if d[:2].isdigit()]))"

# Verify LF line endings across all specification files
! grep -rU $'\r' 0*-*/ README.md docs/i18n/ .github/
```

---

## 5. 精确安装、同步、构建与测试命令

提交代码或发起 Pull Request 前请在本地完整执行以下命令；所有修改必须严格使用 `LF` 换行符且不得残留 `.pyc` 字节码文件。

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

## 6. 环境变量与运行时配置矩阵

严禁提交 `.env`、私钥或 Webhook 密钥；所有敏感凭证必须仅通过 `wrangler secret put` 或 GitHub Actions Secrets 注入。

| 变量 / 绑定名 | 作用域 | 必填 | 用途与安全约束 |
| :--- | :--- | :---: | :--- |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` via `.github/workflows/metarang-core.yml`. |
| Runtime secrets | None on `origin/main` | No | Declarative Markdown specification repository; no runtime credentials or external endpoints on `main`. |

---

## 7. `ci-actions@v2` 四重零妥协质量门禁与活跃审计发现

所有 Pull Request 均受 `WORLD-OF-METARANG/ci-actions@v2` 四重强制门禁（`governance`、`auto-ci`、`security-gate`、`ai-spec-gate`）约束，强制执行 DCO (`git commit -s`)、Conventional Commits、`Citizen-ID`、40 位 Commit SHA 锁定、LF 换行、SHA-256 摘要及零内联安全豁免。

| 门禁层级 | 可复用工作流 | 强制检查范围 |
| :--- | :--- | :--- |
| **第 1 层 — 治理门禁 (Governance)** | `reusable-pr-governance.yml@v2` | 校验 Conventional Commit 标题、`Citizen-ID` (`HM-*`)、DCO `Signed-off-by`、`Task-UID` 及 `task-hub` 关联子议题。 |
| **第 2 层 — 自动 CI (Auto-CI)** | `reusable-auto-ci.yml@v2` | 自动识别技术栈（Python / Node.js / Go / Solidity / JSON / YAML），运行单元测试与 JSON/Schema 零错校验。 |
| **第 3 层 — 安全门禁 (Security Gate)** | `reusable-security-gate.yml@v2` | Gitleaks 密钥扫描、Semgrep SAST（强制 SHA-256 且禁止内联豁免）、Trivy 依赖扫描与 AI Redteam 审查。 |
| **第 4 层 — AI 规范硬门禁** | `reusable-ai-spec-gate.yml@v2` | 基于子议题验收标准的 Gemini 架构合规审计，采用串行队列（`needs: [governance, security-gate]`）。 |

### 7.1 已证实的安全、契约漂移与 CI 审计发现 (`AUDIT-v2026.12.19-R3`)

| 发现编号 | 严重级别 | 源码位置 | 取证观察 |
| :--- | :---: | :--- | :--- |
| **SEC-CA-01** | **HIGH** | `01-tokenomics-economy/README.md .. 08-spatial-3d-ecosystem/README.md` | All 8 domain folders on `origin/main` hold only 3-line Persian stubs with zero formal equations, zero BigInt / fixed-point numerical precision bounds (critical to prevent IEEE-754 rounding drift in PSC/PSD tokenomics and VOD pricing), and zero asymptotic complexity (`Big-O`) proofs. |
| **SEC-CA-02** | **HIGH** | `03-governance-had-e-tasar/README.md & 08-spatial-3d-ecosystem/README.md` | The flagship `Had-e-Tasar` (Threshold of Influence) governance algorithm and 3D spatial/alliance algorithms lack formal anti-collusion, Sybil-resistance, quorum/veto convergence, and deterministic tie-breaking specifications required before on-chain `dao-governance` or Go backend implementation. |
| **SEC-CA-03** | **HIGH** | `.github/workflows/metarang-core.yml:6-58` | `on:` omits `issues: types: [opened, reopened]`, leaving the declared `issue-guard` job unreachable (contradicting bug-only-locked governance); `ai-spec-gate` also runs with `needs: [governance]` only (missing `security-gate`), risking Gemini 429 collisions. |
| **SEC-CA-04** | **MEDIUM** | `Repository root (missing LICENSE, .gitattributes, AGENTS.md, GEMINI.md, metarang.dna.json)` | Constitutional `GNU AGPL-3.0` `LICENSE`, LF-enforcing `.gitattributes`, `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json` are all absent from `origin/main`, and zero automated test suite exists to verify deterministic reference vectors. |
| **SEC-CA-05** | **MEDIUM** | `E2E_HEALTHCHECK.md & catalog ID aliasing` | Scratch probe artifact `E2E_HEALTHCHECK.md` (`2026-12-09T17:21:08Z`) remains committed on `origin/main`; catalog ID `REPO-005` aliases operational ID `REPO-015` across tracking sheets. |

---

## 8. `task-hub` 议题优先流程、XP 归属与五大治理金库

严禁直接向 `main` 推送提交。每次工程变更均须源于 `WORLD-OF-METARANG/task-hub` 批准的任务，在推送分支前完成子议题关联，并在合并后将认证 XP 自动结算至 **XP 贡献积分账本与国际工程履历**。

1. 在推送任何分支**之前**，创建或核验本仓库子议题、指派负责人，并通过 GitHub Sub-Issues API 将其链接到 `WORLD-OF-METARANG/task-hub` 父级 Epic。
2. 在功能分支（`feat/...` 或 `fix/...`）完成实现，在不生成 `.pyc` 的前提下运行本地测试并校验全部文件为纯 LF 换行。
3. 使用 `git commit -s` (DCO) 与包含 `(TASK-UID)` 的 Conventional Commit 规范提交，并在 PR 正文中声明 `Task-UID`、`Citizen-ID` 与 `Closes WORLD-OF-METARANG/core-algorithms#<issue>`。
4. 通过全部 4 项 `ci-actions@v2` 门禁（`0 fail`、`0 pending`），使认证积分（`S_final = S_task × Q_exec`）自动结算进 **XP 贡献积分账本与国际工程履历**。

### 8.1 `task-hub` 优先级演进路线图

| 优先级 | 建议 Task-UID | 父级 Epic | 交付物与验收标准 | 目标影响 |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-CA-01-HAD-E-TASAR-FORMAL-SPEC` | `MR-ALN-01-ALGO` | Publish formal mathematical specification, anti-collusion threat model, `Big-O` complexity bounds, and deterministic golden vectors for `ALG-03` (`Had-e-Tasar`) and `ALG-01` (PSC/PSD tokenomics). | Unblocks verifiable DAO governance and tokenomics implementation. |
| **P0** | `MR-CA-02-FIXED-POINT-DETERMINISM-HARNESS` | `MR-ALN-01-ALGO` | Establish canonical 18-decimal `BigInt`/fixed-point arithmetic standard and cross-language golden-vector test runner (`tests/`) guaranteeing bit-exact parity across Go, Solidity, and TypeScript. | Prevents IEEE-754 floating-point drift and rounding exploits. |
| **P1** | `MR-CA-03-MERGE-PR3-WITH-CI-GATES` | `MR-ALN-01-ALGO` | Audit and harden open PR `#3` (`ALG-02/04/05` TypeScript algorithms), strip unversioned binary `.xlsx` blobs in favor of deterministic JSON/CSV fixtures, and add full unit tests. | Promotes first 3 executable reference algorithms to `main`. |
| **P1** | `MR-CA-04-FIX-WORKFLOW-AND-LICENSE` | `MR-INFRA-03-CI` | Add `GNU AGPL-3.0` `LICENSE`, `.gitattributes`, `AGENTS.md`, `metarang.dna.json`, add `issues:` trigger and `security-gate` dependency to `metarang-core.yml`. | Brings repository into 100% constitutional compliance. |
| **P2** | `MR-CA-05-CLEAN-HEALTHCHECK-AND-SPATIAL` | `MR-ALN-01-ALGO` | Remove stale `E2E_HEALTHCHECK.md` and publish `ALG-06`/`ALG-07`/`ALG-08` spatial VOD and alliance territory complexity proofs. | Completes 8/8 domain specification parity. |

### 8.2 五大治理金库同步归档清单

| 治理金库 | 仓库与分支 | 同步归档路径 |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/core-algorithms/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/core-algorithms.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/core-algorithms.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/core-algorithms-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/core-algorithms.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## 实时治理、跨仓库拓扑与主表（Master Sheet）图谱

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **规范角色与架构层:** `core-algorithms` · `core` / `algorithmic-specifications` (`ci_profile: spec-markdown`) — AST-fingerprinted core domain algorithms registry with BigInt WAD/PPM specs | رجیستری الگوریتم‌های هسته با اثرانگشت AST و مشخصات ممیز ثابت متارنگ
- **GOV-STAGE-11 交付路径:** 标准受控 `PR -> main` 流程 (`dokploy_stage_enabled: false`)
- **治理控制平面仓库:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [动态治理宪章 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上游提供方:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **下游消费方（`LOCKSTEP` 协同节点）:** 无（独立节点或控制平面）
- **已编目核心算法（`GOV-ALGO-10`）:** [`ALG-AI-10`](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/scripts/extract_org_algorithms.py#L78-L80) (compute_ast_fingerprint) · [中央注册表](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **10 标签页主 Google Sheet 实时公开链接（Commenter 权限）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
