# Task Handoff — `MR-FEAT-CA-CELLULAR-ALGOS-USAGE-01`

<div dir="rtl"><strong>مستند تحویل تسک</strong> — افزودن دامنه نهم حاکمیت الگوریتم‌های سلولی کاربرگ جامع (<code>09-sheet-cellular-governance</code>)، ۲۲ الگوریتم <code>ALG-SH-01..22</code>، پیوندهای دوگانه <code>HYBRID_DUAL_LOCKED</code>، گراف ترکیب‌پذیری (DAG) و تله‌متری مصرف روزانه بدون تغییر در ۴۵ اثرانگشت قفل‌شده AST.</div>

## Architecture & Exported Schema (`v1.1.0`)
- **Domain Specification:** `09-sheet-cellular-governance/README.md` & `catalog/sheet-cellular-governance/README.md`
- **Modular Helper (`AE-MOD-01`):** `scripts/cellular_usage_enricher.py` (`<= 122 LOC`)
- **Stage-1 Fields Added to All 87 Entries:** `execution_plane`, `source_repo_or_tab`, `symbol_or_cell_range`, `title_and_logic_fa_en`, `canonical_formula`, `live_formulatext_ref`, `composition_dag`, `active_instances_count`, `daily_exec_estimate`, `sha256_fingerprint`.
- **Verification:** `PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/extract_org_algorithms.py --check` && `PYTHONDONTWRITEBYTECODE=1 pytest -v tests/`
