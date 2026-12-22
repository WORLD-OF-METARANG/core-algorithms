<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / core-algorithms" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/core-algorithms" />
  <meta itemprop="programmingLanguage" content="Markdown Algorithmic Specifications, GitHub Actions YAML, YAML Issue Forms" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="en-US" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ja.md)
> **Architectural Role (`architecture-topology` · `REPO-005`):** Canonical Mathematical Specification, Anti-Collusion Security Proof & 8-Domain Algorithmic Registry (ALG-01 Tokenomics through ALG-08 Spatial 3D, including Had-e-Tasar) for WORLD-OF-METARANG.
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG / `core-algorithms` (`REPO-005`)

`WORLD-OF-METARANG/core-algorithms` (`REPO-005` / operational alias `REPO-015`) is the Tier-1 Mission-Critical mathematical specification, numerical-precision standard, and anti-collusion security registry governing all **8 algorithmic domains** (`ALG-01` Tokenomics & Economy, `ALG-02` Real Estate & VOD Pricing, `ALG-03` Governance & `Had-e-Tasar`, `ALG-04` 13-Tier Citizen Levels & Reputation, `ALG-05` Family Dynasty & Minors, `ALG-06` AI/NPC Automation, `ALG-07` Security & Compliance, `ALG-08` Spatial & 3D Ecosystem) across **WORLD-OF-METARANG**. On `origin/main` (`126e54228b8e`), it establishes the 8-domain scaffold and issue-form review pipeline feeding `dao-governance`, `core-microservices`, `token-psc`, `contracts-citizen-levels`, and `world-3d-server` under **Time-Tunnel SSO**, **Zero-Override CI Gates (`ci-actions@v2`)**, and the **XP Equity Ledger**.

---

## 1. Architectural Role & 4D Governance Taxonomy

All metrics below are verified directly against baseline commit `126e54228b8edb656e26012802c41fe26980580c` (`origin/main`) and `code-graph/snapshots/repos/core-algorithms.symbols.json`.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-005` / alias `REPO-015` · `WORLD-OF-METARANG/core-algorithms` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `architecture-topology` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-1-Mission-Critical` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`88%`** | `audit-engine` |
| **Baseline Commit SHA (`main`)** | `126e54228b8edb656e26012802c41fe26980580c` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only (LICENSE file missing on origin/main — finding SEC-CA-04)` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **15** files (`0` `.pyc`) · **58** src/wf LOC (`58` total code LOC) | AST scan (`origin/main`) |
| **Automated Test Suite** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import pathlib; dirs=[f'0{i}-' for i in range(1,9)]; found=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(n.startswith(d) for n in found) for d in dirs); print('8 ALG domains OK')"` |
| **Indexed AST / Contract Symbols** | **1** symbols / services / workflows / schemas | `code-graph/snapshots/repos/core-algorithms.symbols.json` |
| **Atomic-Lock Peers** | `core-microservices`, `dao-governance`, `token-psc`, `token-psd`, `contracts-citizen-levels`, `world-3d-server` | `repo-topology/topology/edges.json` |

---

## 2. Cross-Repository Architecture & Execution Flows

The following `mermaid` diagrams map verified runtime, contract, and governance dependencies grounded in `origin/main` source files and `repo-topology/topology/edges.json`.

### 2.1 Cross-Repository Topology & Blast-Radius Flowchart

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

### 2.2 End-to-End Operational Execution Sequence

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

## 3. Codebase Anatomy & Complete Exported Symbols Table

Every production module, workflow YAML, Protobuf service, and JSON Schema on `origin/main` (`126e54228b8e`) is indexed below and mirrored in `code-graph/snapshots/repos/core-algorithms.symbols.json`.

| File Path | LOC | Kind | Exported Symbols / Services / Schemas |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |

### 3.1 Complete Indexed Symbols Reference (`1` Symbols)

| Symbol Name | Kind | Source File & Line | Signature / Detail |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |

---

## 4. Contracts, Schemas, ABIs & Verification Matrix

Cross-repository contract alignment verified during `stage2-arch` (`AUDIT-v2026.12.19-R3`), including authoritative digests, schema invariants, and executable verification snippet.

| Verified Contract / Invariant Property | Ground-Truth Value |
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

### 4.1 Canonical Verification & Integration Snippet

```bash
# Verify all 8 mandatory algorithmic domain directories (ALG-01..ALG-08) exist
python3 -c "import pathlib; req=[f'0{i}-' for i in range(1,9)]; dirs=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(d.startswith(r) for d in dirs) for r in req); print('8/8 ALG domains verified:', sorted([d for d in dirs if d[:2].isdigit()]))"

# Verify LF line endings across all specification files
! grep -rU $'\r' 0*-*/ README.md docs/i18n/ .github/
```

---

## 5. Exact Install, Sync, Build & Test Commands

Execute these verified local commands before committing or opening a Pull Request. All commands preserve LF-only line endings and avoid leaving untracked `.pyc` bytecode artifacts.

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

## 6. Environment & Runtime Configuration Matrix

Never commit `.env` files, private keys, or webhook secrets. Configure runtime secrets exclusively through Cloudflare `wrangler secret put` or GitHub Actions repository/organization secrets.

| Variable / Binding | Scope | Required | Purpose & Security Constraint |
| :--- | :--- | :---: | :--- |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` via `.github/workflows/metarang-core.yml`. |
| Runtime secrets | None on `origin/main` | No | Declarative Markdown specification repository; no runtime credentials or external endpoints on `main`. |

---

## 7. Zero-Override 4-Gate `ci-actions@v2` Governance & Active Forensic Findings

Every Pull Request is governed by the four mandatory `WORLD-OF-METARANG/ci-actions@v2` gates (`governance`, `auto-ci`, `security-gate`, `ai-spec-gate`) enforcing DCO (`git commit -s`), Conventional Commits, valid `Citizen-ID`, 40-char Commit SHA action pinning, LF line endings, SHA-256 hashing, and zero inline scanner suppressions.

| Gate Layer | Workflow Caller | Enforcement Scope |
| :--- | :--- | :--- |
| **Layer 1 — Governance** | `reusable-pr-governance.yml@v2` | Conventional Commit title, `Citizen-ID` (`HM-*`), DCO `Signed-off-by`, `Task-UID`, and `task-hub` linked sub-issue verification. |
| **Layer 2 — Auto-CI** | `reusable-auto-ci.yml@v2` | Stack detection (Python / Node.js / Go / Solidity / JSON / YAML), deterministic unit tests, and zero-error JSON/schema linting. |
| **Layer 3 — Security Gate** | `reusable-security-gate.yml@v2` | Gitleaks secret scan, Semgrep SAST (SHA-256 mandatory, zero inline bypasses), Trivy dependency scan, and AI Redteam review. |
| **Layer 4 — AI Spec Hard Gate** | `reusable-ai-spec-gate.yml@v2` | Gemini architectural compliance audit against linked sub-issue acceptance criteria, sequential queueing (`needs: [governance, security-gate]`). |

### 7.1 Verified Security, Drift & CI Findings (`AUDIT-v2026.12.19-R3`)

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-CA-01** | **HIGH** | `01-tokenomics-economy/README.md .. 08-spatial-3d-ecosystem/README.md` | All 8 domain folders on `origin/main` hold only 3-line Persian stubs with zero formal equations, zero BigInt / fixed-point numerical precision bounds (critical to prevent IEEE-754 rounding drift in PSC/PSD tokenomics and VOD pricing), and zero asymptotic complexity (`Big-O`) proofs. |
| **SEC-CA-02** | **HIGH** | `03-governance-had-e-tasar/README.md & 08-spatial-3d-ecosystem/README.md` | The flagship `Had-e-Tasar` (Threshold of Influence) governance algorithm and 3D spatial/alliance algorithms lack formal anti-collusion, Sybil-resistance, quorum/veto convergence, and deterministic tie-breaking specifications required before on-chain `dao-governance` or Go backend implementation. |
| **SEC-CA-03** | **HIGH** | `.github/workflows/metarang-core.yml:6-58` | `on:` omits `issues: types: [opened, reopened]`, leaving the declared `issue-guard` job unreachable (contradicting bug-only-locked governance); `ai-spec-gate` also runs with `needs: [governance]` only (missing `security-gate`), risking Gemini 429 collisions. |
| **SEC-CA-04** | **MEDIUM** | `Repository root (missing LICENSE, .gitattributes, AGENTS.md, GEMINI.md, metarang.dna.json)` | Constitutional `GNU AGPL-3.0` `LICENSE`, LF-enforcing `.gitattributes`, `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json` are all absent from `origin/main`, and zero automated test suite exists to verify deterministic reference vectors. |
| **SEC-CA-05** | **MEDIUM** | `E2E_HEALTHCHECK.md & catalog ID aliasing` | Scratch probe artifact `E2E_HEALTHCHECK.md` (`2026-12-09T17:21:08Z`) remains committed on `origin/main`; catalog ID `REPO-005` aliases operational ID `REPO-015` across tracking sheets. |

---

## 8. `task-hub` Issue-First Workflow, XP Attribution & Governance Vaults

No direct commits to `main` are permitted. Every engineering change originates as an approved issue in `WORLD-OF-METARANG/task-hub`, links a repository sub-issue assigned before branch push, and settles verified XP into the international open-source portfolio upon merge.

1. Verify or create the linked repository sub-issue, assign the contributor, and attach it to its parent `WORLD-OF-METARANG/task-hub` epic via the GitHub Sub-Issues API **before** pushing any branch.
2. Implement changes on a scoped feature branch (`feat/...` or `fix/...`), run local tests without leaving `.pyc` binaries, and verify LF-only line endings.
3. Sign every commit with `git commit -s` (DCO) using Conventional Commit format referencing `(TASK-UID)`, and declare `Task-UID`, `Citizen-ID`, and `Closes WORLD-OF-METARANG/core-algorithms#<issue>` in the PR body.
4. Pass all 4 `ci-actions@v2` gates with `0 fail` and `0 pending` so verified XP (`S_final = S_task × Q_exec`) settles automatically into the **XP Equity Ledger**.

### 8.1 Prioritized `task-hub` Evolution Roadmap

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-CA-01-HAD-E-TASAR-FORMAL-SPEC` | `MR-ALN-01-ALGO` | Publish formal mathematical specification, anti-collusion threat model, `Big-O` complexity bounds, and deterministic golden vectors for `ALG-03` (`Had-e-Tasar`) and `ALG-01` (PSC/PSD tokenomics). | Unblocks verifiable DAO governance and tokenomics implementation. |
| **P0** | `MR-CA-02-FIXED-POINT-DETERMINISM-HARNESS` | `MR-ALN-01-ALGO` | Establish canonical 18-decimal `BigInt`/fixed-point arithmetic standard and cross-language golden-vector test runner (`tests/`) guaranteeing bit-exact parity across Go, Solidity, and TypeScript. | Prevents IEEE-754 floating-point drift and rounding exploits. |
| **P1** | `MR-CA-03-MERGE-PR3-WITH-CI-GATES` | `MR-ALN-01-ALGO` | Audit and harden open PR `#3` (`ALG-02/04/05` TypeScript algorithms), strip unversioned binary `.xlsx` blobs in favor of deterministic JSON/CSV fixtures, and add full unit tests. | Promotes first 3 executable reference algorithms to `main`. |
| **P1** | `MR-CA-04-FIX-WORKFLOW-AND-LICENSE` | `MR-INFRA-03-CI` | Add `GNU AGPL-3.0` `LICENSE`, `.gitattributes`, `AGENTS.md`, `metarang.dna.json`, add `issues:` trigger and `security-gate` dependency to `metarang-core.yml`. | Brings repository into 100% constitutional compliance. |
| **P2** | `MR-CA-05-CLEAN-HEALTHCHECK-AND-SPATIAL` | `MR-ALN-01-ALGO` | Remove stale `E2E_HEALTHCHECK.md` and publish `ALG-06`/`ALG-07`/`ALG-08` spatial VOD and alliance territory complexity proofs. | Completes 8/8 domain specification parity. |

### 8.2 Synchronized Five-Vault Forensic Archive

| Governance Vault | Repository & Branch | Synchronized Artifact Path |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/core-algorithms/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/core-algorithms.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/core-algorithms.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/core-algorithms-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/core-algorithms.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance, Cross-Repo Topology & Master Sheet Graph

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Canonical Role & Layer:** `core-algorithms` · `core` / `algorithmic-specifications` (`ci_profile: spec-markdown`) — AST-fingerprinted core domain algorithms registry with BigInt WAD/PPM specs | رجیستری الگوریتم‌های هسته با اثرانگشت AST و مشخصات ممیز ثابت متارنگ
- **GOV-STAGE-11 Delivery Route:** Direct governance-gated `PR -> main` (`dokploy_stage_enabled: false`)
- **Governance Control Plane:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Living Constitution `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Upstream Providers:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **Downstream Consumers (`LOCKSTEP` Peers):** None (independent leaf/control-plane node)
- **Cataloged Core Algorithms (`GOV-ALGO-10`):** [`ALG-AI-10`](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/scripts/extract_org_algorithms.py#L78-L80) (compute_ast_fingerprint) · [Central Registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Live 10-Tab Master Google Sheet (Public Commenter Deep-Links):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
