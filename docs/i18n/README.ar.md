<div dir="rtl" lang="ar-SA">

<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / core-algorithms" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/core-algorithms" />
  <meta itemprop="programmingLanguage" content="Markdown Algorithmic Specifications, GitHub Actions YAML, YAML Issue Forms" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ar-SA" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**اللغات الرسمية (7/7):** [English](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ja.md)
> **الدور المعماري (`architecture-topology` · `REPO-005`):** المرجع الرسمي للمواصفات الرياضية وإثباتات الأمان المضادة للتواطؤ وسجل المجالات الخوارزمية الثمانية (`ALG-01` حتى `ALG-08` شاملاً خوارزمية حد التأثير Had-e-Tasar) لعالم متارنغ (ميتافيرس الألوان).
<!-- METARANG-7LANG-HEADER-END -->

# عالم متارنغ (ميتافيرس الألوان) / `core-algorithms` (`REPO-005`)

يمثّل مستودع **`WORLD-OF-METARANG/core-algorithms`** (`REPO-005` / المعرّف التشغيلي `REPO-015`) السجل الرياضي والأمني من المستوى `Tier-1-Mission-Critical` الذي يغطي **المجالات الخوارزمية الثمانية** في **عالم متارنغ (ميتافيرس الألوان)**: `ALG-01` اقتصاد الرموز، `ALG-02` تسعير العقارات وVOD، `ALG-03` الحوكمة وخوارزمية **حد التأثير (`Had-e-Tasar`)**، `ALG-04` مستويات المواطنة الـ 13، `ALG-05` السلالة العائلية والقُصّر، `ALG-06` الذكاء الاصطناعي وNPC، `ALG-07` الأمان والامتثال، و`ALG-08` المنظومة المكانية ثلاثية الأبعاد، مع ربط مباشر بـ `dao-governance` و`core-microservices` ضمن **بوابة الدخول الموحد نفق الزمن (SSO)** و**بوابات الجودة والأمان الأربع `ci-actions@v2`** و**سجل نقاط الخبرة XP والسيرة الدولية**.

---

## ١. الدور المعماري والتصنيف الحوكمي رباعي الأبعاد (4D Governance Taxonomy)

جميع المقاييس أدناه موثّقة مباشرةً من الالتزام الأساسي `126e54228b8edb656e26012802c41fe26980580c` (`origin/main`) ولقطة `code-graph/snapshots/repos/core-algorithms.symbols.json`.

| البُعد الحوكمي | القيمة الموثّقة من الشيفرة المصدرية (Ground-Truth) | مصدر الدليل |
| :--- | :--- | :--- |
| **معرّف واسم المستودع** | `REPO-005` / alias `REPO-015` · `WORLD-OF-METARANG/core-algorithms` | `audit-engine/catalog/index-40-repos.json` |
| **البُعد ١ — الفرع العلمي** | `architecture-topology` | `catalog/index-40-repos.json` |
| **البُعد ٢ — مستوى التنفيذ (Execution Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **البُعد ٣ — مستوى الحرجية (Criticality Tier)** | `Tier-1-Mission-Critical` | `catalog/index-40-repos.json` |
| **البُعد ٤ — إصدار التدقيق ونسبة الجاهزية** | `AUDIT-v2026.12.19-R3` · **`88%`** | `audit-engine` |
| **بصمة الالتزام الأساسي (`main`)** | `126e54228b8edb656e26012802c41fe26980580c` | `git rev-parse origin/main` |
| **الترخيص والملكية** | `AGPL-3.0-only (LICENSE file missing on origin/main — finding SEC-CA-04)` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **حجم الشيفرة والملفات** | **15** files (`0` `.pyc`) · **58** src/wf LOC (`58` total code LOC) | AST scan (`origin/main`) |
| **مجموعة الاختبارات الآلية** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import pathlib; dirs=[f'0{i}-' for i in range(1,9)]; found=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(n.startswith(d) for n in found) for d in dirs); print('8 ALG domains OK')"` |
| **الرموز المفهرسة AST والعقود** | **1** symbols / services / workflows / schemas | `code-graph/snapshots/repos/core-algorithms.symbols.json` |
| **أقران القفل الذري (Atomic-Lock Peers)** | `core-microservices`, `dao-governance`, `token-psc`, `token-psd`, `contracts-citizen-levels`, `world-3d-server` | `repo-topology/topology/edges.json` |

---

## ٢. المعمارية العابرة للمستودعات ومخططات التدفق والتنفيذ

تعرض مخططات `mermaid` التالية الاعتماديات التشغيلية والعقود والحوكمة المستخرجة مباشرة من فرع `origin/main` وملف `repo-topology/topology/edges.json`.

### ٢.١ مخطط طوبولوجيا المستودعات ونطاق التأثير (Flowchart)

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

### ٢.٢ تسلسل التنفيذ التشغيلي الشامل (Sequence Diagram)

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

## ٣. تشريح الشيفرة المصدرية وجدول الرموز المصدّرة الكامل

جميع الوحدات الإنتاجية وسير العمل YAML وخدمات Protobuf ومخططات JSON في `origin/main` (`126e54228b8e`) مفهرسة أدناه ومتزامنة في `code-graph/snapshots/repos/core-algorithms.symbols.json`.

| مسار الملف | عدد الأسطر (LOC) | النوع | الرموز / الخدمات / المخططات المصدّرة |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |

### ٣.١ المرجع الكامل للرموز المفهرسة (`1` رمزاً)

| اسم الرمز | النوع | الملف والسطر | التوقيع / التفاصيل |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |

---

## ٤. مصفوفة التحقق من العقود والمخططات وملفات ABI

توافق العقود العابرة للمستودعات الموثّق خلال مرحلة `stage2-arch` (`AUDIT-v2026.12.19-R3`) شاملاً بصمات SHA-256 وثوابت المخططات ومقتطف التحقق التنفيذي.

| خاصية العقد / القاعدة الموثّقة | القيمة الموثّقة من الشيفرة |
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

### ٤.١ مقتطف التحقق والتكامل القياسي

```bash
# Verify all 8 mandatory algorithmic domain directories (ALG-01..ALG-08) exist
python3 -c "import pathlib; req=[f'0{i}-' for i in range(1,9)]; dirs=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(d.startswith(r) for d in dirs) for r in req); print('8/8 ALG domains verified:', sorted([d for d in dirs if d[:2].isdigit()]))"

# Verify LF line endings across all specification files
! grep -rU $'\r' 0*-*/ README.md docs/i18n/ .github/
```

---

## ٥. أوامر التثبيت والمزامنة والبناء والاختبار الدقيقة

نفّذ الأوامر المحلية التالية قبل الالتزام أو فتح طلب سحب (Pull Request)، مع الحفاظ على نهايات الأسطر `LF` وعدم ترك ملفات `.pyc` ثنائية.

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

## ٦. مصفوفة متغيرات البيئة وتكوين وقت التشغيل

لا تلتزم أبداً بملفات `.env` أو المفاتيح الخاصة أو أسرار Webhook؛ اضبط الأسرار حصرياً عبر `wrangler secret put` أو أسرار GitHub Actions.

| المتغير / الربط (Binding) | النطاق | إلزامي | الغرض والقيد الأمني |
| :--- | :--- | :---: | :--- |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` via `.github/workflows/metarang-core.yml`. |
| Runtime secrets | None on `origin/main` | No | Declarative Markdown specification repository; no runtime credentials or external endpoints on `main`. |

---

## ٧. حوكمة بوابات الجودة والأمان الأربع `ci-actions@v2` ونتائج التدقيق النشطة

يخضع كل طلب سحب للبوابات الإلزامية الأربع في `WORLD-OF-METARANG/ci-actions@v2` (`governance` و`auto-ci` و`security-gate` و`ai-spec-gate`) التي تفرض توقيع DCO (`git commit -s`)، والالتزامات القياسية، ومعرّف المواطن (`Citizen-ID`)، وتثبيت إجراءات GitHub ببصمة 40 محرفاً، ونهايات `LF`، وتجزئة SHA-256، ومنع أي استثناءات مضمّنة للماسحات الأمنية.

| طبقة البوابة | سير العمل المستدعى | نطاق الإنفاذ والتحقق |
| :--- | :--- | :--- |
| **الطبقة ١ — الحوكمة (Governance)** | `reusable-pr-governance.yml@v2` | التحقق من عنوان Conventional Commit ومعرّف `Citizen-ID` (`HM-*`) وتوقيع DCO (`Signed-off-by`) ومعرّف `Task-UID` وربط القضية الفرعية في `task-hub`. |
| **الطبقة ٢ — التكامل التلقائي (Auto-CI)** | `reusable-auto-ci.yml@v2` | اكتشاف المكدس التقني (Python / Node.js / Go / Solidity / JSON / YAML)، وتشغيل اختبارات الوحدة والتحقق من سلامة المخططات. |
| **الطبقة ٣ — بوابة الأمان (Security Gate)** | `reusable-security-gate.yml@v2` | فحص الأسرار عبر Gitleaks والتحليل الساكن Semgrep SAST (إلزام SHA-256 ومنع الاستثناءات المضمّنة) وفحص Trivy واختبار الفريق الأحمر بالذكاء الاصطناعي. |
| **الطبقة ٤ — بوابة مواصفات AI الصارمة** | `reusable-ai-spec-gate.yml@v2` | تدقيق الامتثال المعماري عبر Gemini مقابل معايير قبول القضية الفرعية بترتيب تسلسلي (`needs: [governance, security-gate]`). |

### ٧.١ نتائج التدقيق الأمني وانحراف العقود وCI (`AUDIT-v2026.12.19-R3`)

| معرّف النتيجة | الخطورة | الموقع في الشيفرة | الملاحظة الجنائية الموثّقة |
| :--- | :---: | :--- | :--- |
| **SEC-CA-01** | **HIGH** | `01-tokenomics-economy/README.md .. 08-spatial-3d-ecosystem/README.md` | All 8 domain folders on `origin/main` hold only 3-line Persian stubs with zero formal equations, zero BigInt / fixed-point numerical precision bounds (critical to prevent IEEE-754 rounding drift in PSC/PSD tokenomics and VOD pricing), and zero asymptotic complexity (`Big-O`) proofs. |
| **SEC-CA-02** | **HIGH** | `03-governance-had-e-tasar/README.md & 08-spatial-3d-ecosystem/README.md` | The flagship `Had-e-Tasar` (Threshold of Influence) governance algorithm and 3D spatial/alliance algorithms lack formal anti-collusion, Sybil-resistance, quorum/veto convergence, and deterministic tie-breaking specifications required before on-chain `dao-governance` or Go backend implementation. |
| **SEC-CA-03** | **HIGH** | `.github/workflows/metarang-core.yml:6-58` | `on:` omits `issues: types: [opened, reopened]`, leaving the declared `issue-guard` job unreachable (contradicting bug-only-locked governance); `ai-spec-gate` also runs with `needs: [governance]` only (missing `security-gate`), risking Gemini 429 collisions. |
| **SEC-CA-04** | **MEDIUM** | `Repository root (missing LICENSE, .gitattributes, AGENTS.md, GEMINI.md, metarang.dna.json)` | Constitutional `GNU AGPL-3.0` `LICENSE`, LF-enforcing `.gitattributes`, `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json` are all absent from `origin/main`, and zero automated test suite exists to verify deterministic reference vectors. |
| **SEC-CA-05** | **MEDIUM** | `E2E_HEALTHCHECK.md & catalog ID aliasing` | Scratch probe artifact `E2E_HEALTHCHECK.md` (`2026-12-09T17:21:08Z`) remains committed on `origin/main`; catalog ID `REPO-005` aliases operational ID `REPO-015` across tracking sheets. |

---

## ٨. سير عمل `task-hub` القائم على القضايا وتخصيص XP والخزائن الحوكمية الخمس

تُمنع الالتزامات المباشرة على الفرع `main`. يبدأ كل تعديل هندسي بقضية معتمدة في `WORLD-OF-METARANG/task-hub`، تُربط بقضية فرعية في المستودع قبل دفع الفرع، وتُسوّى نقاط XP الموثّقة تلقائياً في **سجل نقاط الخبرة XP والسيرة الدولية** بعد الدمج.

١. أنشئ أو تحقّق من القضية الفرعية للمستودع، وعيّن المنفّذ، واربطها بالملحمة الأب في `WORLD-OF-METARANG/task-hub` عبر GitHub Sub-Issues API **قبل** دفع أي فرع.
٢. نفّذ التغييرات على فرع مخصّص (`feat/...` أو `fix/...`)، وشغّل الاختبارات المحلية دون توليد `.pyc`، وتحقّق من نهايات الأسطر `LF`.
٣. وقّع كل التزام بـ `git commit -s` (DCO) وفق Conventional Commits مع تضمين `(TASK-UID)`، واذكر `Task-UID` و`Citizen-ID` و`Closes WORLD-OF-METARANG/core-algorithms#<issue>` في وصف طلب السحب.
٤. اجتز بوابات `ci-actions@v2` الأربع (0 أخطاء و0 معلّق) لتسوية نقاط الخبرة (`S_final = S_task × Q_exec`) تلقائياً في **سجل نقاط الخبرة XP والسيرة الدولية**.

### ٨.١ خارطة طريق التطوير ذات الأولوية في `task-hub`

| الأولوية | معرّف المهمة المقترح | الملحمة الأب | المخرجات ومعايير القبول | الأثر المؤسسي |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-CA-01-HAD-E-TASAR-FORMAL-SPEC` | `MR-ALN-01-ALGO` | Publish formal mathematical specification, anti-collusion threat model, `Big-O` complexity bounds, and deterministic golden vectors for `ALG-03` (`Had-e-Tasar`) and `ALG-01` (PSC/PSD tokenomics). | Unblocks verifiable DAO governance and tokenomics implementation. |
| **P0** | `MR-CA-02-FIXED-POINT-DETERMINISM-HARNESS` | `MR-ALN-01-ALGO` | Establish canonical 18-decimal `BigInt`/fixed-point arithmetic standard and cross-language golden-vector test runner (`tests/`) guaranteeing bit-exact parity across Go, Solidity, and TypeScript. | Prevents IEEE-754 floating-point drift and rounding exploits. |
| **P1** | `MR-CA-03-MERGE-PR3-WITH-CI-GATES` | `MR-ALN-01-ALGO` | Audit and harden open PR `#3` (`ALG-02/04/05` TypeScript algorithms), strip unversioned binary `.xlsx` blobs in favor of deterministic JSON/CSV fixtures, and add full unit tests. | Promotes first 3 executable reference algorithms to `main`. |
| **P1** | `MR-CA-04-FIX-WORKFLOW-AND-LICENSE` | `MR-INFRA-03-CI` | Add `GNU AGPL-3.0` `LICENSE`, `.gitattributes`, `AGENTS.md`, `metarang.dna.json`, add `issues:` trigger and `security-gate` dependency to `metarang-core.yml`. | Brings repository into 100% constitutional compliance. |
| **P2** | `MR-CA-05-CLEAN-HEALTHCHECK-AND-SPATIAL` | `MR-ALN-01-ALGO` | Remove stale `E2E_HEALTHCHECK.md` and publish `ALG-06`/`ALG-07`/`ALG-08` spatial VOD and alliance territory complexity proofs. | Completes 8/8 domain specification parity. |

### ٨.٢ الأرشيف الجنائي المتزامن عبر الخزائن الخمس

| الخزينة الحوكمية | المستودع والفرع | مسار الملف المؤرشف |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/core-algorithms/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/core-algorithms.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/core-algorithms.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/core-algorithms-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/core-algorithms.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## مخطط الحوكمة الحي وطوبولوجيا المستودعات وجدول البيانات المركزي

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **الدور المعماري والطبقة:** `core-algorithms` · `core` / `algorithmic-specifications` (`ci_profile: spec-markdown`) — AST-fingerprinted core domain algorithms registry with BigInt WAD/PPM specs | رجیستری الگوریتم‌های هسته با اثرانگشت AST و مشخصات ممیز ثابت متارنگ
- **مسار التسليم GOV-STAGE-11:** مسار قياسي محكوم بالبوابات `PR -> main` (`dokploy_stage_enabled: false`)
- **مستودعات مستوى التحكم الحوكمي:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [الدستور الحي `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **المزودون الأعلى (Upstream):** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **المستهلكون الأدنى (أقران `LOCKSTEP`):** لا يوجد (عقدة مستقلة أو مستوى تحكم)
- **الخوارزميات الأساسية المسجلة (`GOV-ALGO-10`):** [`ALG-AI-10`](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/scripts/extract_org_algorithms.py#L78-L80) (compute_ast_fingerprint) · [السجل المركزي](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **جدول Google المركزي ذو 10 علامات تبويب (روابط مباشرة للتعليق):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->

</div>
