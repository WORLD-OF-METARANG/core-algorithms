# MR-FEAT-CA-ALLTIME-HISTORY-ALGOS-01 — All-Time (Historical + Live) Cellular Algorithms

- **Task-UID:** `MR-FEAT-CA-ALLTIME-HISTORY-ALGOS-01` · **Citizen-ID:** `HM-2000001`
- **Catalog:** `117` verified algorithms (`63 CODE_AST`, `52 SHEET_CELL_FORMULA`, `2 HYBRID_DUAL_LOCKED`; `45/45` locked code ASTs preserved).

## English
- Registers `ALG-SH-46..ALG-SH-52` sourced from `task-hub/scripts/sheets_compiler/alltime_history_formulas.py`:
  - `ALG-SH-46` All-Time Registered Tasks (`Dashboard_Summary!B40`), `ALG-SH-47` All-Time Completed Tasks (`B41`), `ALG-SH-48` All-Time Merged PRs (`B42`), `ALG-SH-49` All-Time Verified Code Deliveries (`B43`), `ALG-SH-50` L1..L4 tier rollup (`B44`), `ALG-SH-51` Zone D SCI-01..08 all-time feeder (`H88:H95`), `ALG-SH-52` Contributors_Master `kpi_type` AllTimeTasks label (`J3:J200`).
- Updates `ALG-SH-31` (`Repo_Registry!J3` `HistTasks=` enrichment) and shifts `ALG-SH-03..09` FORMULATEXT refs by `+5` rows to track the five new Page-1 Zone A rows.
- Historical baseline is always `Historical_Tasks_Catalog!B2` (`1,676` unique tasks, never `1,688` split-author credits); governed-era control metrics stay live-scoped.

## فارسی
<div dir="rtl">

- ثبت الگوریتم‌های سلولی `ALG-SH-46..ALG-SH-52` برای تجمیع «تمام دوران» (تاریخی + زنده): وظایف ثبت‌شده، وظایف تکمیل‌شده، PRهای ادغام‌شده، تحویل‌های کد تأییدشده، توزیع سطوح L1..L4، تغذیه‌کننده شاخه‌های علمی ناحیه D و برچسب KPI متخصصان.
- به‌روزرسانی `ALG-SH-31` با شمارش وظایف تاریخی هر مخزن و جابه‌جایی ارجاع‌های `ALG-SH-03..09` به میزان ۵ ردیف.

</div>

## Verification
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/extract_org_algorithms.py --check
PYTHONDONTWRITEBYTECODE=1 pytest -v tests/
```
