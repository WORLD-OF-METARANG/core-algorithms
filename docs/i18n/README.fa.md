<div dir="rtl" lang="fa-IR">

<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / core-algorithms" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/core-algorithms" />
  <meta itemprop="programmingLanguage" content="Markdown Algorithmic Specifications, GitHub Actions YAML, YAML Issue Forms" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="fa-IR" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**زبان‌های رسمی (۷/۷):** [English](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/docs/i18n/README.ja.md)
> **نقش معماری (`architecture-topology` · `REPO-005`):** مرجع رسمی مشخصات ریاضی، اثبات‌های امنیتی ضدتبانی و رجیستری ۸ حوزه اصلی الگوریتم‌ها (`ALG-01` توکنومیکس تا `ALG-08` فضایی سه‌بعدی شامل الگوریتم حد تأثیر) برای متاورس رنگ (متارنگ).
<!-- METARANG-7LANG-HEADER-END -->

# متاورس رنگ (متارنگ) / `core-algorithms` (`REPO-005`)

مخزن **`WORLD-OF-METARANG/core-algorithms`** (`REPO-005` / شناسه عملیاتی `REPO-015`) رجیستری حیاتی سطح `Tier-1-Mission-Critical` برای تدوین ریاضی، استاندارد دقت عددی و اثبات‌های ضدتبانی در **۸ حوزه اصلی الگوریتم‌های** **متاورس رنگ (متارنگ)** است (`ALG-01` توکنومیکس و اقتصاد، `ALG-02` قیمت‌گذاری املاک و VOD، `ALG-03` حکمرانی و الگوریتم **حد تأثیر / Had-e-Tasar**، `ALG-04` ۱۳ سطح شهروندی و امتیازدهی، `ALG-05` سلسله خانوادگی و زیر ۱۸ سال، `ALG-06` هوش مصنوعی و NPC، `ALG-07` امنیت و انطباق، `ALG-08` اکوسیستم فضایی و سه‌بعدی). این مخزن مبنای ریاضی `dao-governance`، `core-microservices`، `token-psc` و `world-3d-server` را در چارچوب **احراز هویت یکپارچه تونل زمان (SSO)**، **دروازه‌های چهارگانه بدون استثنای `ci-actions@v2`** و **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** تعیین می‌کند.

---

## ۱. نقش معماری و طبقه‌بندی حاکمیتی چهاربعدی (4D Governance Taxonomy)

تمامی شاخص‌های جدول زیر مستقیماً از کامیت پایه `126e54228b8edb656e26012802c41fe26980580c` (`origin/main`) و اسنپ‌شات `code-graph/snapshots/repos/core-algorithms.symbols.json` راستی‌آزمایی شده‌اند.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و اسلاگ مخزن** | `REPO-005` / alias `REPO-015` · `WORLD-OF-METARANG/core-algorithms` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `architecture-topology` | `catalog/index-40-repos.json` |
| **بُعد ۲ — صفحه اجرا (Execution Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **بُعد ۳ — سطح بحرانیت (Criticality Tier)** | `Tier-1-Mission-Critical` | `catalog/index-40-repos.json` |
| **بُعد ۴ — نسخه ممیزی و امتیاز آمادگی** | `AUDIT-v2026.12.19-R3` · **`88%`** | `audit-engine` |
| **هش کامیت پایه (`main`)** | `126e54228b8edb656e26012802c41fe26980580c` | `git rev-parse origin/main` |
| **مجوز و مالکیت کد** | `AGPL-3.0-only (LICENSE file missing on origin/main — finding SEC-CA-04)` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **ابعاد کدبیس و فایل‌ها** | **15** files (`0` `.pyc`) · **58** src/wf LOC (`58` total code LOC) | AST scan (`origin/main`) |
| **مجموعه آزمون‌های خودکار** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import pathlib; dirs=[f'0{i}-' for i in range(1,9)]; found=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(n.startswith(d) for n in found) for d in dirs); print('8 ALG domains OK')"` |
| **نمادهای استخراج‌شده AST و قراردادها** | **1** symbols / services / workflows / schemas | `code-graph/snapshots/repos/core-algorithms.symbols.json` |
| **همتایان قفل اتمی (Atomic-Lock Peers)** | `core-microservices`, `dao-governance`, `token-psc`, `token-psd`, `contracts-citizen-levels`, `world-3d-server` | `repo-topology/topology/edges.json` |

---

## ۲. معماری میان‌مخزنی و نمودارهای جریان اجرا

نمودارهای `mermaid` زیر وابستگی‌های واقعی زمان اجرا، قراردادهای بین‌مخزنی و مسیرهای حاکمیتی مستخرج از شاخه `origin/main` و `repo-topology/topology/edges.json` را نمایش می‌دهند.

### ۲.۱ نمودار توپولوژی میان‌مخزنی و شعاع انفجار (Flowchart)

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

### ۲.۲ نمودار توالی اجرایی سرتاسری (Sequence Diagram)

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

## ۳. کالبدشکافی کدبیس و جدول کامل نمادهای استخراج‌شده

تمامی ماژول‌های عملیاتی، ورک‌فلوهای YAML، سرویس‌های Protobuf و اسکیماهای JSON روی شاخه `origin/main` (`126e54228b8e`) در جداول زیر و فایل `code-graph/snapshots/repos/core-algorithms.symbols.json` ثبت شده‌اند.

| مسیر فایل | خطوط کد (LOC) | نوع | نمادها / سرویس‌ها / اسکیماهای صادرشده |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |

### ۳.۱ مرجع کامل نمادهای ایندکس‌شده (`1` نماد)

| نام نماد | نوع | فایل منبع و خط | امضا / جزئیات |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |

---

## ۴. ماتریس راستی‌آزمایی قراردادها، اسکیماها و ABIها

هم‌ترازی قراردادهای میان‌مخزنی تأییدشده در مرحله `stage2-arch` (`AUDIT-v2026.12.19-R3`) شامل هش‌های SHA-256، قفل‌های اسکیما و دستورالعمل اجرایی اعتبارسنجی.

| ویژگی قرارداد / قاعده حاکمیتی | مقدار واقعی راستی‌آزمایی‌شده |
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

### ۴.۱ نمونه کد و دستور استاندارد اعتبارسنجی و یکپارچه‌سازی

```bash
# Verify all 8 mandatory algorithmic domain directories (ALG-01..ALG-08) exist
python3 -c "import pathlib; req=[f'0{i}-' for i in range(1,9)]; dirs=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(d.startswith(r) for d in dirs) for r in req); print('8/8 ALG domains verified:', sorted([d for d in dirs if d[:2].isdigit()]))"

# Verify LF line endings across all specification files
! grep -rU $'\r' 0*-*/ README.md docs/i18n/ .github/
```

---

## ۵. دستورات دقیق نصب، همگام‌سازی، ساخت و اجرای تست‌ها

پیش از ثبت کامیت یا ارسال Pull Request، دستورات زیر را به‌صورت محلی اجرا کنید. تمامی فایل‌ها باید پایان خط `LF` داشته باشند و هیچ فایل باینری `.pyc` ردیابی‌نشده باقی نماند.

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

## ۶. ماتریس متغیرهای محیطی و پیکربندی زمان اجرا

هرگز فایل‌های `.env`، کلیدهای خصوصی یا رمزهای Webhook را کامیت نکنید. تمامی اسرار اجرایی منحصراً از طریق `wrangler secret put` یا Secrets گیت‌هاب تنظیم می‌شوند.

| متغیر / اتصال (Binding) | دامنه اجرا | الزامی | کاربرد و الزام امنیتی |
| :--- | :--- | :---: | :--- |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` via `.github/workflows/metarang-core.yml`. |
| Runtime secrets | None on `origin/main` | No | Declarative Markdown specification repository; no runtime credentials or external endpoints on `main`. |

---

## ۷. حاکمیت چهاردروازه‌ای بدون استثنای `ci-actions@v2` و یافته‌های فعال ممیزی

هر Pull Request مشمول چهار دروازه اجباری `WORLD-OF-METARANG/ci-actions@v2` (`governance`، `auto-ci`، `security-gate`، `ai-spec-gate`) است که امضای DCO (`git commit -s`)، کامیت استاندارد، شناسه شهروندی (`Citizen-ID`)، پین ۴۰-کاراکتری SHA اکشن‌ها، پایان خط LF، هش SHA-256 و ممنوعیت کامل دور زدن اسکنرهای امنیتی را اعمال می‌کنند.

| لایه دروازه | ورک‌فلو فراخوانی‌شده | دامنه کنترل و اعتبارسنجی |
| :--- | :--- | :--- |
| **لایه ۱ — حاکمیت (Governance)** | `reusable-pr-governance.yml@v2` | اعتبارسنجی عنوان Conventional Commit، شناسه `Citizen-ID` (`HM-*`)، امضای DCO (`Signed-off-by`)، شناسه `Task-UID` و اتصال به ساب‌ایشو در `task-hub`. |
| **لایه ۲ — آزمون خودکار (Auto-CI)** | `reusable-auto-ci.yml@v2` | تشخیص خودکار پشته (Python / Node.js / Go / Solidity / JSON / YAML)، اجرای آزمون‌های واحد و بررسی صحت ساختار JSON/Schema. |
| **لایه ۳ — دروازه امنیت (Security Gate)** | `reusable-security-gate.yml@v2` | اسکن اسرار با Gitleaks، تحلیل ایستای Semgrep SAST (الزام SHA-256 و صفر استثنای درون‌خطی)، اسکن وابستگی Trivy و تیم قرمز هوشمند (AI Redteam). |
| **لایه ۴ — دروازه سخت مشخصات AI** | `reusable-ai-spec-gate.yml@v2` | ممیزی انطباق معماری توسط Gemini بر اساس معیارهای پذیرش ساب‌ایشو با صف‌بندی ترتیبی (`needs: [governance, security-gate]`). |

### ۷.۱ یافته‌های تأییدشده امنیت، انحراف قرارداد و CI (`AUDIT-v2026.12.19-R3`)

| شناسه یافته | شدت | موقعیت دقیق در کد | مشاهده کالبدشکافی |
| :--- | :---: | :--- | :--- |
| **SEC-CA-01** | **HIGH** | `01-tokenomics-economy/README.md .. 08-spatial-3d-ecosystem/README.md` | All 8 domain folders on `origin/main` hold only 3-line Persian stubs with zero formal equations, zero BigInt / fixed-point numerical precision bounds (critical to prevent IEEE-754 rounding drift in PSC/PSD tokenomics and VOD pricing), and zero asymptotic complexity (`Big-O`) proofs. |
| **SEC-CA-02** | **HIGH** | `03-governance-had-e-tasar/README.md & 08-spatial-3d-ecosystem/README.md` | The flagship `Had-e-Tasar` (Threshold of Influence) governance algorithm and 3D spatial/alliance algorithms lack formal anti-collusion, Sybil-resistance, quorum/veto convergence, and deterministic tie-breaking specifications required before on-chain `dao-governance` or Go backend implementation. |
| **SEC-CA-03** | **HIGH** | `.github/workflows/metarang-core.yml:6-58` | `on:` omits `issues: types: [opened, reopened]`, leaving the declared `issue-guard` job unreachable (contradicting bug-only-locked governance); `ai-spec-gate` also runs with `needs: [governance]` only (missing `security-gate`), risking Gemini 429 collisions. |
| **SEC-CA-04** | **MEDIUM** | `Repository root (missing LICENSE, .gitattributes, AGENTS.md, GEMINI.md, metarang.dna.json)` | Constitutional `GNU AGPL-3.0` `LICENSE`, LF-enforcing `.gitattributes`, `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json` are all absent from `origin/main`, and zero automated test suite exists to verify deterministic reference vectors. |
| **SEC-CA-05** | **MEDIUM** | `E2E_HEALTHCHECK.md & catalog ID aliasing` | Scratch probe artifact `E2E_HEALTHCHECK.md` (`2026-12-09T17:21:08Z`) remains committed on `origin/main`; catalog ID `REPO-005` aliases operational ID `REPO-015` across tracking sheets. |

---

## ۸. گردش‌کار ایشومحور `task-hub`، تخصیص XP و پنج خزانه حاکمیتی

کامیت مستقیم روی شاخه `main` ممنوع است. هر تغییر مهندسی از یک تسک مصوب در `WORLD-OF-METARANG/task-hub` آغاز می‌شود، پیش از Push شاخه به ساب‌ایشوی مخزن متصل می‌گردد و پس از مرج، امتیاز XP آن در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت می‌شود.

۱. پیش از Push هر شاخه جدید، ساب‌ایشوی مخزن را ایجاد یا تأیید کرده، به مجری تخصیص دهید و از طریق GitHub Sub-Issues API به اپیک والد در `WORLD-OF-METARANG/task-hub` متصل کنید.
۲. تغییرات را روی شاخه استاندارد (`feat/...` یا `fix/...`) پیاده‌سازی کنید، تست‌های محلی را بدون تولید `.pyc` اجرا نمایید و پایان خط LF را بررسی کنید.
۳. تمامی کامیت‌ها را با `git commit -s` (امضای DCO) و قالب Conventional Commits شامل `(TASK-UID)` ثبت کرده و در متن PR فیلدهای `Task-UID`، `Citizen-ID` و `Closes WORLD-OF-METARANG/core-algorithms#<issue>` را درج نمایید.
۴. پس از پاس کامل هر ۴ دروازه `ci-actions@v2` (صفر خطا و صفر در انتظار)، امتیاز نهایی (`S_final = S_task × Q_exec`) به‌صورت خودکار در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** تسویه می‌شود.

### ۸.۱ نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-CA-01-HAD-E-TASAR-FORMAL-SPEC` | `MR-ALN-01-ALGO` | Publish formal mathematical specification, anti-collusion threat model, `Big-O` complexity bounds, and deterministic golden vectors for `ALG-03` (`Had-e-Tasar`) and `ALG-01` (PSC/PSD tokenomics). | Unblocks verifiable DAO governance and tokenomics implementation. |
| **P0** | `MR-CA-02-FIXED-POINT-DETERMINISM-HARNESS` | `MR-ALN-01-ALGO` | Establish canonical 18-decimal `BigInt`/fixed-point arithmetic standard and cross-language golden-vector test runner (`tests/`) guaranteeing bit-exact parity across Go, Solidity, and TypeScript. | Prevents IEEE-754 floating-point drift and rounding exploits. |
| **P1** | `MR-CA-03-MERGE-PR3-WITH-CI-GATES` | `MR-ALN-01-ALGO` | Audit and harden open PR `#3` (`ALG-02/04/05` TypeScript algorithms), strip unversioned binary `.xlsx` blobs in favor of deterministic JSON/CSV fixtures, and add full unit tests. | Promotes first 3 executable reference algorithms to `main`. |
| **P1** | `MR-CA-04-FIX-WORKFLOW-AND-LICENSE` | `MR-INFRA-03-CI` | Add `GNU AGPL-3.0` `LICENSE`, `.gitattributes`, `AGENTS.md`, `metarang.dna.json`, add `issues:` trigger and `security-gate` dependency to `metarang-core.yml`. | Brings repository into 100% constitutional compliance. |
| **P2** | `MR-CA-05-CLEAN-HEALTHCHECK-AND-SPATIAL` | `MR-ALN-01-ALGO` | Remove stale `E2E_HEALTHCHECK.md` and publish `ALG-06`/`ALG-07`/`ALG-08` spatial VOD and alliance territory complexity proofs. | Completes 8/8 domain specification parity. |

### ۸.۲ بایگانی همگام‌سازی‌شده پنج خزانه حاکمیتی

| خزانه حاکمیتی | مخزن و شاخه فعال | مسیر فایل بایگانی‌شده |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/core-algorithms/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/core-algorithms.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/core-algorithms.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/core-algorithms-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/core-algorithms.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## گراف زندهٔ حاکمیت، توپولوژی میان‌مخزنی و گوگل‌شیت مرکزی

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **نقش رسمی و لایهٔ معماری:** `core-algorithms` · `core` / `algorithmic-specifications` (`ci_profile: spec-markdown`) — AST-fingerprinted core domain algorithms registry with BigInt WAD/PPM specs | رجیستری الگوریتم‌های هسته با اثرانگشت AST و مشخصات ممیز ثابت متارنگ
- **مسیر تحویل GOV-STAGE-11:** مسیر استاندارد `PR -> main` با گیت‌های حاکمیتی (`dokploy_stage_enabled: false`)
- **مخزن‌های صفحهٔ کنترل حاکمیت:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [قانون اساسی زنده `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **تأمین‌کنندگان بالادستی:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **مصرف‌کنندگان پایین‌دستی (همتایان `LOCKSTEP`):** ندارد (گره مستقل یا صفحهٔ کنترل)
- **الگوریتم‌های ثبت‌شدهٔ هسته (`GOV-ALGO-10`):** [`ALG-AI-10`](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/scripts/extract_org_algorithms.py#L78-L80) (compute_ast_fingerprint) · [رجیستری مرکزی](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **گوگل‌شیت مرکزی ۱۰ تبه (لینک‌های مستقیم عمومی با سطح Commenter):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->

</div>
