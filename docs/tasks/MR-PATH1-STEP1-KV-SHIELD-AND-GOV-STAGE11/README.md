# Task Handoff: `MR-PATH1-STEP1-KV-SHIELD-AND-GOV-STAGE11` (`core-algorithms`)

- **Master Hub Issue:** `WORLD-OF-METARANG/task-hub#145`
- **Sub-Issue:** `WORLD-OF-METARANG/core-algorithms#16`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## English Summary
1. Hardened `.github/workflows/auto-sync-algorithms.yml` to resolve `GH006` protected-branch push failures (run `50904826515`):
   - Mints a short-lived Governance App installation token via 40-char SHA-pinned `actions/create-github-app-token@f418cff399f7aef4c2f0ad47e25ca7a6abbdd6fc` (`v3.4.0`) whenever `GOVERNANCE_APP_ID` / `GOVERNANCE_APP_PRIVATE_KEY` are available (checked safely via an output step without `secrets.*` inside `if:`).
   - Falls back cleanly to pushing `chore/auto-sync-algorithms-<repo>` and opening/updating a governance-compliant PR (with DCO sign-off and AGPL-3.0 compliance checkboxes) if direct push to protected `main` is declined.
2. Re-synchronized `ALG-SEC-05` (`github-bale-router/worker.js#L208-L228`, `shouldSuppressDuplicateBaleMessage`, SHA-256 `b512b7692365af7f8c68a5bafff7244e7eca680daa0bd6007da4e234f785e01d`) against `github-bale-router@84509e28ade1`.
3. Added regression unit test `test_auto_sync_workflow_app_token_and_pr_fallback` in `tests/test_workflow_ci.py`.

## فارسی — خلاصه تحویلی
1. ورک‌فلو `.github/workflows/auto-sync-algorithms.yml` برای رفع خطای `GH006` روی شاخه محافظت‌شده `main` ارتقا یافت: صدور توکن موقت اپلیکیشن حاکمیتی با `actions/create-github-app-token` (پین ۴۰ کاراکتری) همراه با مسیر پشتیبان ایجاد/به‌روزرسانی PR خودکار (`chore/auto-sync-algorithms-<repo>`).
2. اثرانگشت و لینک خطی الگوریتم `ALG-SEC-05` برای مخزن `github-bale-router` (`84509e28ade1`) بازهمگام‌سازی و در کاتالوگ ثبت شد.
3. تست رگرسیون در `tests/test_workflow_ci.py` افزوده شد.

## Verification Commands
```bash
python3 -B scripts/extract_org_algorithms.py --check
python3 -B -m pytest -v tests/
```
