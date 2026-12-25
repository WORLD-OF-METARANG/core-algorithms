# AI Agent Engineering Guide — `WORLD-OF-METARANG/core-algorithms` (`REPO-005`)

## 0. Autonomous Preflight Bootloader
Before designing, editing, or opening Pull Requests in `WORLD-OF-METARANG/core-algorithms` (`REPO-005`, operational alias `REPO-015`), AI agents MUST run live preflight discovery:
- **Local CLI Preflight:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos core-algorithms`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["core-algorithms"] })`
- **Living Constitution (`v2.9.0`):** [`WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Algorithm Registry:** [`catalog/algorithms-registry.json`](./catalog/algorithms-registry.json) · Index: [`catalog/README.md`](./catalog/README.md)

This repository is the canonical mathematical specification vault (`01-tokenomics-economy` through `08-spatial-3d-ecosystem`) and organization-wide AST fingerprint algorithm registry for the **WORLD-OF-METARANG** hyperscale open-source mesh (`100M+` concurrent user architecture; active repositories resolved dynamically from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` with zero hardcoded repository counts per `AE-HC-02`). Machine-readable metadata resides in `metarang.dna.json`.

## 1. Architectural Identity & Criticality
- **Layer / Science Branch:** `core` / `algorithmic-specifications`
- **Criticality Tier:** `Tier-1-Mission-Critical` (`GNU AGPL-3.0-only`)
- **Deployment Plane:** `AI-Governance-Specs` (`declarative-schema-or-ci`)

## 2. Pre-Merge Atomic Refactor & Algorithm Registry Guards
- **Atomic Lock Peers:** `ci-actions`, `task-hub`, `core-microservices`, `dao-governance`, `token-psc`, `token-psd`, `contracts-citizen-levels`, `world-3d-server`
- **Invariant-Locked Registry Extractor (`ALG-AI-10` / `CG-ALGO-01`):** Any edit to `scripts/extract_org_algorithms.py` or `catalog/algorithms-registry.json` MUST preserve live SHA-256 AST fingerprint parity (`python3 -B scripts/extract_org_algorithms.py --check`) and include deterministic unit-test coverage in `tests/`.
- **Zero-Override & Constitutional Hygiene:** Enforce strict `LF` (`\n`) line endings, default-deny `permissions: {}` at workflow root, 40-char Commit SHA pinning for all third-party GitHub Actions, zero tracked `.pyc` or scratch probe files, DCO sign-off (`git commit -s`), and valid `Task-UID` & `Citizen-ID`.

## 3. Mandatory Verification Commands
- `PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/extract_org_algorithms.py --check`
- `PYTHONDONTWRITEBYTECODE=1 pytest -v tests/`
