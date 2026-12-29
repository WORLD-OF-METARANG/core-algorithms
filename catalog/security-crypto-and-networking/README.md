# Security, Cryptography, Zero-Trust Auth & Edge Quota Shields (`security-crypto-and-networking`)

<div dir="rtl"><strong>امنیت، رمزنگاری، احراز هویت و سپرهای لبه</strong> — رده تخصصی الگوریتم‌های استخراج‌شده از مخازن فعال سازمان <code>WORLD-OF-METARANG</code></div>

> **Verified At (UTC):** `2026-12-29T20:47:18Z` · **Algorithms in Category:** `11` · **Registry:** [`../algorithms-registry.json`](../algorithms-registry.json)

| Algo ID | Title (EN / FA) | Repo & Permalink | Lang | Complexity (T / S) | Lock | Test Coverage | SHA-256 AST Fingerprint |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`ALG-SEC-01`** | SSR-Safe AST HTML Sanitizer & SafeHtml Renderer<br/>پاکسازی AST-محور HTML امن در سمت سرور (SafeHtml) | [`web-nextjs/src/components/utils/SafeHtml.tsx#L101-L126`](https://github.com/WORLD-OF-METARANG/web-nextjs/blob/main/src/components/utils/SafeHtml.tsx#L101-L126) | `TypeScript` | `O(N)` / `O(N)` | 🔒 Locked | ✅ covered | `a9c98f770084ac86` |
| **`ALG-SEC-02`** | OAuth 2.1 Authorization Grant, PKCE & Consent Engine<br/>موتور مجوز OAuth 2.1، چالش PKCE و رضایت کاربر | [`sso-core/internal/application/oauth.go#L33-L43`](https://github.com/WORLD-OF-METARANG/sso-core/blob/main/internal/application/oauth.go#L33-L43) | `Go` | `O(1)` / `O(1)` | 🔒 Locked | ✅ covered | `2e01e9bc5f647096` |
| **`ALG-SEC-03`** | Asymmetric RSA/JWT Access Token Signer & Claims Verifier<br/>امضای نامتقارن توکن دسترسی JWT و اعتبارسنجی ادعاها | [`sso-core/internal/infrastructure/security/jwt.go#L98-L135`](https://github.com/WORLD-OF-METARANG/sso-core/blob/main/internal/infrastructure/security/jwt.go#L98-L135) | `Go` | `O(1)` / `O(1)` | 🔒 Locked | ✅ covered | `52bfad209877af91` |
| **`ALG-SEC-04`** | QUIC / HTTP/3 Strict TLS 1.3, Dual-Hop mTLS & Zero 0-RTT Auditor<br/>ممیز سیاست امنیتی QUIC/HTTP3، TLS 1.3 و ممنوعیت 0-RTT | [`security-http3-api/scripts/validate_http3_security.py#L7-L34`](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/scripts/validate_http3_security.py#L7-L34) | `Python` | `O(L)` / `O(L)` | 🔒 Locked | ✅ covered | `93c0b4ae13c78889` |
| **`ALG-SEC-05`** | Constant-Time HMAC-SHA256 Webhook Guard, Semantic Dedup & 3-Bot Failover<br/>تأیید HMAC-SHA256 زمان‌ثابت، حذف تکرار معنایی و افزونگی سه‌رباتی بله | [`github-bale-router/worker.js#L208-L228`](https://github.com/WORLD-OF-METARANG/github-bale-router/blob/main/worker.js#L208-L228) | `JavaScript` | `O(1)` / `O(K)` | 🔒 Locked | ✅ covered | `b512b7692365af7f` |
| **`ALG-SEC-06`** | SafeKV Fail-Open LRU Quota Shield (Zero Non-Merge KV Writes)<br/>سپر سهمیه SafeKV با کش LRU و صفر نوشتن در وب‌هوک غیرمرج | [`task-hub/worker/src/index.js#L359-L372`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/worker/src/index.js#L359-L372) | `JavaScript` | `O(1)` / `O(C)` | 🔒 Locked | ✅ covered | `bd0ba833ef15ad88` |
| **`ALG-SEC-07`** | WebSocket Gateway Token-Authenticated Connection Hub & CORS Guard<br/>هاب وب‌سوکت با احراز هویت توکن و محافظ CORS | [`core-microservices/services/websocket-gateway/internal/hub/hub.go#L161-L163`](https://github.com/WORLD-OF-METARANG/core-microservices/blob/main/services/websocket-gateway/internal/hub/hub.go#L161-L163) | `Go` | `O(1)` / `O(U)` | 🔒 Locked | ✅ covered | `5fba074014b44d36` |
| **`ALG-SEC-08`** | Edge MCP Dual-Tier Sliding Window Rate Limiter<br/>محدودکننده نرخ دوسطحی دروازه Edge MCP | [`ai-mcp-server/src/middleware/rateLimit.ts#L9-L39`](https://github.com/WORLD-OF-METARANG/ai-mcp-server/blob/main/src/middleware/rateLimit.ts#L9-L39) | `TypeScript` | `O(1)` / `O(1)` | 🔒 Locked | ✅ covered | `b42c54f3342313cb` |
| **`ALG-SEC-09`** | SSO Web Client Identity & Password Complexity Validator<br/>اعتبارسنج سیاست گذرواژه و هویت ثبت‌نام در کلاینت SSO | [`sso-web/src/features/auth/registration-validation.ts#L76-L96`](https://github.com/WORLD-OF-METARANG/sso-web/blob/main/src/features/auth/registration-validation.ts#L76-L96) | `TypeScript` | `O(L)` / `O(1)` | 🔓 Tracked | ✅ covered | `081c2343061328e8` |
| **`ALG-SEC-10`** | Admin Content Webhook Signed Delivery & Retry Dispatcher<br/>ارسال‌کننده امضاشده وب‌هوک‌های محتوای پنل مدیریت | [`admin-panel/app/Services/ContentWebhooks/DeliveryService.php#L12-L12`](https://github.com/WORLD-OF-METARANG/admin-panel/blob/main/app/Services/ContentWebhooks/DeliveryService.php#L12-L12) | `PHP` | `O(D)` / `O(1)` | 🔓 Tracked | ✅ covered | `7b13f090da2405ea` |
| **`ALG-SEC-11`** | Design-System Dark/RTL Baseline Token Parity & WCAG Contrast Guard<br/>نگهبان توکن‌های پایه حالت تاریک/راست‌به‌چپ و کنتراست WCAG | [`ui-ux/00-design-system/tokens/colors-dark.json#L3-L3`](https://github.com/WORLD-OF-METARANG/ui-ux/blob/main/00-design-system/tokens/colors-dark.json#L3-L3) | `JSON` | `O(T)` / `O(T)` | 🔓 Tracked | ✅ covered | `1d7578f0a4edd6fc` |

## Mathematical & Logical Invariants

### `ALG-SEC-01` — SSR-Safe AST HTML Sanitizer & SafeHtml Renderer
- **Source:** [`web-nextjs/src/components/utils/SafeHtml.tsx#L101-L126`](https://github.com/WORLD-OF-METARANG/web-nextjs/blob/main/src/components/utils/SafeHtml.tsx#L101-L126) (`parseAttributes`)
- **SHA-256 AST Fingerprint:** `a9c98f770084ac8693b2d10104ecaaf101cbc115f27fc3f9714af5d1eeb319ee`
- **Test Coverage:** `covered` (`src/lib/webhook/security-remediation.test.ts`)
- **Invariant:** Strips all script/event-handler attributes and unsafe javascript:/data: URIs without relying on browser DOM globals.
- **Invariant:** Pure deterministic parser safe for Next.js SSR and React hydration.

### `ALG-SEC-02` — OAuth 2.1 Authorization Grant, PKCE & Consent Engine
- **Source:** [`sso-core/internal/application/oauth.go#L33-L43`](https://github.com/WORLD-OF-METARANG/sso-core/blob/main/internal/application/oauth.go#L33-L43) (`SupportsGrant`)
- **SHA-256 AST Fingerprint:** `2e01e9bc5f647096880241fff859fadb4f8272356294e6c2e522b6b996f5f553`
- **Test Coverage:** `covered` (`cmd/api/config_test.go`, `internal/application/oauth_test.go`, `internal/infrastructure/mysql/identifiers_test.go`, `internal/infrastructure/mysql/import_test.go`, `internal/infrastructure/mysql/import_timezone_test.go`)
- **Invariant:** Enforces strict OAuth 2.1 grant validation, PKCE S256 verification, and single-use authorization codes.

### `ALG-SEC-03` — Asymmetric RSA/JWT Access Token Signer & Claims Verifier
- **Source:** [`sso-core/internal/infrastructure/security/jwt.go#L98-L135`](https://github.com/WORLD-OF-METARANG/sso-core/blob/main/internal/infrastructure/security/jwt.go#L98-L135) (`VerifyAccess`)
- **SHA-256 AST Fingerprint:** `52bfad209877af91bbeca63ce73e69afa5461d4ebe33e75764ae51c47ebec34f`
- **Test Coverage:** `covered` (`internal/infrastructure/security/jwt_test.go`, `internal/infrastructure/security/passport_test.go`)
- **Invariant:** Rejects alg:none/symmetric downgrade tokens and strictly validates exp, nbf, aud, and signature.

### `ALG-SEC-04` — QUIC / HTTP/3 Strict TLS 1.3, Dual-Hop mTLS & Zero 0-RTT Auditor
- **Source:** [`security-http3-api/scripts/validate_http3_security.py#L7-L34`](https://github.com/WORLD-OF-METARANG/security-http3-api/blob/main/scripts/validate_http3_security.py#L7-L34) (`validate_policy_dict`)
- **SHA-256 AST Fingerprint:** `93c0b4ae13c788898c390ac834c07093cec20fb01085f34b9d39fc2ce626478e`
- **Test Coverage:** `covered` (`tests/test_http3_security_policy.py`)
- **Invariant:** Enforces HTTP/3-only UDP 443 transport, dual-hop mTLS verification, and strictly forbids 0-RTT early data replay.

### `ALG-SEC-05` — Constant-Time HMAC-SHA256 Webhook Guard, Semantic Dedup & 3-Bot Failover
- **Source:** [`github-bale-router/worker.js#L208-L228`](https://github.com/WORLD-OF-METARANG/github-bale-router/blob/main/worker.js#L208-L228) (`shouldSuppressDuplicateBaleMessage`)
- **SHA-256 AST Fingerprint:** `b512b7692365af7f8c68a5bafff7244e7eca680daa0bd6007da4e234f785e01d`
- **Test Coverage:** `covered` (`tests/cf-loader.mjs`, `tests/forensic-links.test.mjs`, `tests/router.test.mjs`, `tests/sheets-health.test.mjs`)
- **Invariant:** Suppresses duplicate Bale alerts within semantic deduplication window using SHA-256 semantic hashes.
- **Invariant:** Fails over deterministically across 3 Bale bots without Markdown parse-mode corruption.

### `ALG-SEC-06` — SafeKV Fail-Open LRU Quota Shield (Zero Non-Merge KV Writes)
- **Source:** [`task-hub/worker/src/index.js#L359-L372`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/worker/src/index.js#L359-L372) (`isRoutineIgnoredWebhook`)
- **SHA-256 AST Fingerprint:** `bd0ba833ef15ad8862839fa73b515c51b1b7d898f576dfd5ef2c1fa6c01b5350`
- **Test Coverage:** `covered` (`tests/test_audit_webhook_client.py`, `tests/test_forensic_4wave_dispatcher.py`, `tests/test_full_main_ancestry_contributors.py`, `tests/test_mfl_blame_calibration.py`, `tests/test_mr_gov_dynamic_n_01.py`)
- **Invariant:** Guarantees 0 KV write operations for routine non-merging webhook deliveries.
- **Invariant:** Fails open safely on Cloudflare KV quota exhaustion without crashing governance routing.

### `ALG-SEC-07` — WebSocket Gateway Token-Authenticated Connection Hub & CORS Guard
- **Source:** [`core-microservices/services/websocket-gateway/internal/hub/hub.go#L161-L163`](https://github.com/WORLD-OF-METARANG/core-microservices/blob/main/services/websocket-gateway/internal/hub/hub.go#L161-L163) (`ServeHTTP`)
- **SHA-256 AST Fingerprint:** `5fba074014b44d365f63153308cea11a3930667ef1ebc6a56483e89fd97e86a6`
- **Test Coverage:** `covered` (`services/features-service/internal/handler/http_search_route_test.go`, `services/notifications-service/internal/middleware/auth_resilience_test.go`, `services/websocket-gateway/cmd/server/cors_test.go`, `services/websocket-gateway/cmd/server/routes_test.go`, `shared/pkg/auth/account_security_middleware_test.go`)
- **Invariant:** Validates origin allowlist and bearer JWT before upgrading WebSocket connections.

### `ALG-SEC-08` — Edge MCP Dual-Tier Sliding Window Rate Limiter
- **Source:** [`ai-mcp-server/src/middleware/rateLimit.ts#L9-L39`](https://github.com/WORLD-OF-METARANG/ai-mcp-server/blob/main/src/middleware/rateLimit.ts#L9-L39) (`evaluateEdgeRateLimit`)
- **SHA-256 AST Fingerprint:** `b42c54f3342313cbd086acc71d429ede39f75302661cb35e85f9cb124ada6b18`
- **Test Coverage:** `covered` (`tests/health.test.mjs`, `tests/test_polyrepo_mcp.mjs`, `tests/workflow-ci.test.mjs`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Separates public and internal_agent rate-limit buckets per caller identity.

### `ALG-SEC-09` — SSO Web Client Identity & Password Complexity Validator
- **Source:** [`sso-web/src/features/auth/registration-validation.ts#L76-L96`](https://github.com/WORLD-OF-METARANG/sso-web/blob/main/src/features/auth/registration-validation.ts#L76-L96) (`registrationErrors`)
- **SHA-256 AST Fingerprint:** `081c2343061328e878b007d2355d4d5be502889055167eef87e36c9b5ec250d3`
- **Test Coverage:** `covered` (`tests/account.spec.ts`, `tests/global-setup.ts`, `tests/guest-entry.spec.ts`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Enforces uniform client-side password entropy and identity formatting aligned with sso-core.

### `ALG-SEC-10` — Admin Content Webhook Signed Delivery & Retry Dispatcher
- **Source:** [`admin-panel/app/Services/ContentWebhooks/DeliveryService.php#L12-L12`](https://github.com/WORLD-OF-METARANG/admin-panel/blob/main/app/Services/ContentWebhooks/DeliveryService.php#L12-L12) (`class DeliveryService`)
- **SHA-256 AST Fingerprint:** `7b13f090da2405eaecd56936d3612bb3bce7a42cd877837180ef725a3f20217f`
- **Test Coverage:** `covered` (`tests/Feature/ContentWebhooks/ContentWebhookTest.php`, `tests/Feature/ContentWebhooks/ModuleLifecycleTest.php`, `tests/Feature/ContentWebhooks/TranslationWebhookTest.php`, `tests/Support/webhook-process.php`)
- **Invariant:** Signs outbound webhook payloads and records delivery outcomes atomically.

### `ALG-SEC-11` — Design-System Dark/RTL Baseline Token Parity & WCAG Contrast Guard
- **Source:** [`ui-ux/00-design-system/tokens/colors-dark.json#L3-L3`](https://github.com/WORLD-OF-METARANG/ui-ux/blob/main/00-design-system/tokens/colors-dark.json#L3-L3) (`base_standard`)
- **SHA-256 AST Fingerprint:** `1d7578f0a4edd6fcc92018e7bc6ee08b0ae05322cf4befc187b5b8ebcf87525c`
- **Test Coverage:** `covered` (`tests/test_workflow_ci.py`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Preserves Dark Mode (#090D16) + RTL Persian baseline design tokens across all web portals.
