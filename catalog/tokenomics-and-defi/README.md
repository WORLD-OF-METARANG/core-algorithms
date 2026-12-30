# Tokenomics, DeFi Liquidity & Sovereign Real Estate Pricing (`tokenomics-and-defi`)

<div dir="rtl"><strong>توکنومیکس، نقدینگی دیفای و قیمت‌گذاری املاک حاکمیتی</strong> — رده تخصصی الگوریتم‌های استخراج‌شده از مخازن فعال سازمان <code>WORLD-OF-METARANG</code></div>

> **Verified At (UTC):** `2026-12-30T11:10:13Z` · **Algorithms in Category:** `10` · **Registry:** [`../algorithms-registry.json`](../algorithms-registry.json)

| Algo ID | Title (EN / FA) | Repo & Permalink | Lang | Complexity (T / S) | Lock | Test Coverage | SHA-256 AST Fingerprint |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`ALG-TOK-01`** | PSC 10% Annual Exponential Decay Treasury Release Schedule<br/>برنامه آزادسازی خزانه PSC با میرایی نمایی ۱۰٪ سالانه | [`token-psc/src/PSCTreasury.sol#L210-L253`](https://github.com/WORLD-OF-METARANG/token-psc/blob/main/src/PSCTreasury.sol#L210-L253) | `Solidity` | `O(1)` / `O(1)` | 🔒 Locked | ✅ covered | `9da6e319d2cb7ef5` |
| **`ALG-TOK-02`** | PSC Merkle Proof Vested Airdrop & Timelock Clawback<br/>ایردراپ زمان‌بندی‌شده با اثبات مرکل و بازپس‌گیری تایم‌لاک PSC | [`token-psc/src/MerkleAirdrop.sol#L93-L114`](https://github.com/WORLD-OF-METARANG/token-psc/blob/main/src/MerkleAirdrop.sol#L93-L114) | `Solidity` | `O(log N)` / `O(1)` | 🔒 Locked | ✅ covered | `f62900d27ee5c385` |
| **`ALG-TOK-03`** | PSD Sovereign Stable Token Mint & Linear Vesting Release<br/>ضرب توکن PSD و آزادسازی خطی وستینگ | [`token-psd/PSD.sol#L66-L74`](https://github.com/WORLD-OF-METARANG/token-psd/blob/main/PSD.sol#L66-L74) | `Solidity` | `O(1)` / `O(1)` | 🔒 Locked | ✅ covered | `2d96106eef0ba388` |
| **`ALG-TOK-04`** | Uniswap V3 Q64.96 Fixed-Point Price Sqrt & Pool Tick Encoder<br/>کدگذاری جذر قیمت Q64.96 و تیک استخر یونی‌سواپ نسخه ۳ | [`defi-uniswap-liquidity/deploy-uniswap-pool.js#L44-L53`](https://github.com/WORLD-OF-METARANG/defi-uniswap-liquidity/blob/main/deploy-uniswap-pool.js#L44-L53) | `JavaScript` | `O(log B)` / `O(1)` | 🔒 Locked | ✅ covered | `aa481cf13030f89d` |
| **`ALG-TOK-05`** | Sovereign 3D Real-Estate Collection Registry & NFT Ownership<br/>رجیستری املاک حاکمیتی سه‌بعدی و مالکیت NFT برج آریانا | [`contracts-sovereign-assets/Ariyana tower/AriyanaTower.sol#L58-L93`](https://github.com/WORLD-OF-METARANG/contracts-sovereign-assets/blob/main/Ariyana%20tower/AriyanaTower.sol#L58-L93) | `Solidity` | `O(1)` / `O(1)` | 🔒 Locked | ✅ covered | `a0ac6f4df9ac7f6f` |
| **`ALG-TOK-06`** | VOD Sovereign Land Feature Pricing & Valuation Engine<br/>موتور قیمت‌گذاری و ارزش‌گذاری املاک مجازی VOD | [`core-microservices/services/features-service/internal/service/feature_pricing_service.go#L44-L110`](https://github.com/WORLD-OF-METARANG/core-microservices/blob/main/services/features-service/internal/service/feature_pricing_service.go#L44-L110) | `Go` | `O(1)` / `O(1)` | 🔒 Locked | ✅ covered | `b5123fdf7b2cfd2e` |
| **`ALG-TOK-07`** | Commercial Citizen Income & Spending Bucket Aggregator<br/>محاسبه‌گر دسته‌ای درآمد و هزینه تجاری شهروندان | [`core-microservices/services/commercial-service/internal/service/income_spending_calculator.go#L60-L70`](https://github.com/WORLD-OF-METARANG/core-microservices/blob/main/services/commercial-service/internal/service/income_spending_calculator.go#L60-L70) | `Go` | `O(T)` / `O(B)` | 🔓 Tracked | ✅ covered | `1a348c9a9330de31` |
| **`ALG-TOK-08`** | 3D Marketplace Cart Pricing & Checkout Orchestration<br/>محاسبه سبد خرید و تسویه حساب فروشگاه سه‌بعدی | [`shop-3d-api/app/Services/CheckoutService.php#L16-L16`](https://github.com/WORLD-OF-METARANG/shop-3d-api/blob/main/app/Services/CheckoutService.php#L16-L16) | `PHP` | `O(I)` / `O(I)` | 🔓 Tracked | ✅ covered | `9c738a685bc7e0a6` |
| **`ALG-TOK-09`** | Frontend 3D Store Multi-Step Checkout State Machine<br/>ماشین حالت چندمرحله‌ای تسویه حساب فروشگاه سه‌بعدی | [`shop-3d-web/components/checkout/CheckoutFlow.tsx#L161-L250`](https://github.com/WORLD-OF-METARANG/shop-3d-web/blob/main/components/checkout/CheckoutFlow.tsx#L161-L250) | `TypeScript` | `O(I)` / `O(I)` | 🔓 Tracked | ✅ covered | `bc3663511ee03693` |
| **`ALG-TOK-10`** | Arbitrum ABI Registry Compiler & SHA-256 Parity Digester<br/>کامپایلر رجیستری ABI آربیتروم و اثرانگشت SHA-256 | [`blockchain-abi/scripts/build-abi-registry.mjs#L38-L91`](https://github.com/WORLD-OF-METARANG/blockchain-abi/blob/main/scripts/build-abi-registry.mjs#L38-L91) | `JavaScript` | `O(A)` / `O(A)` | 🔒 Locked | ✅ covered | `a7bd814f3ef59aff` |

## Mathematical & Logical Invariants

### `ALG-TOK-01` — PSC 10% Annual Exponential Decay Treasury Release Schedule
- **Source:** [`token-psc/src/PSCTreasury.sol#L210-L253`](https://github.com/WORLD-OF-METARANG/token-psc/blob/main/src/PSCTreasury.sol#L210-L253) (`releaseAnnual`)
- **SHA-256 AST Fingerprint:** `9da6e319d2cb7ef5cda93c1b14a9dc0a017551f0e153f86ca36ea56f5f84bd1a`
- **Test Coverage:** `covered` (`src/testPSC.t.sol`)
- **Invariant:** Annual release equals 10% of remaining treasury balance using integer fixed-point arithmetic (zero IEEE-754 drift).
- **Invariant:** Protected by ReentrancyGuard and AccessControl EXECUTOR_ROLE with 365-day epoch spacing.

### `ALG-TOK-02` — PSC Merkle Proof Vested Airdrop & Timelock Clawback
- **Source:** [`token-psc/src/MerkleAirdrop.sol#L93-L114`](https://github.com/WORLD-OF-METARANG/token-psc/blob/main/src/MerkleAirdrop.sol#L93-L114) (`claimAirdrop`)
- **SHA-256 AST Fingerprint:** `f62900d27ee5c385fd178d5ce324d995c64164a26ac26b4fe2a795eba66fc312`
- **Test Coverage:** `covered` (`src/testPSC.t.sol`)
- **Invariant:** Every claim verifies a keccak256 Merkle proof and prevents double-claim via per-address state.
- **Invariant:** Clawback is strictly gated behind TIMELOCK_ROLE after deadline.

### `ALG-TOK-03` — PSD Sovereign Stable Token Mint & Linear Vesting Release
- **Source:** [`token-psd/PSD.sol#L66-L74`](https://github.com/WORLD-OF-METARANG/token-psd/blob/main/PSD.sol#L66-L74) (`releasableAmount`)
- **SHA-256 AST Fingerprint:** `2d96106eef0ba3883f5dae2a721247d9cc8f1d925190b419e85883582a325714`
- **Test Coverage:** `covered` (`core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Releasable balance increases monotonically linearly from start to cliff+duration and never exceeds total allocation.
- **Invariant:** Release transfers are guarded by ReentrancyGuard.

### `ALG-TOK-04` — Uniswap V3 Q64.96 Fixed-Point Price Sqrt & Pool Tick Encoder
- **Source:** [`defi-uniswap-liquidity/deploy-uniswap-pool.js#L44-L53`](https://github.com/WORLD-OF-METARANG/defi-uniswap-liquidity/blob/main/deploy-uniswap-pool.js#L44-L53) (`encodePriceSqrt`)
- **SHA-256 AST Fingerprint:** `aa481cf13030f89d1e393aade1ace503aecc6b0696be82810ae6c5483dce4632`
- **Test Coverage:** `covered` (`test/testuniswap-pool.fork.test.js`, `testuniswap-pool.fork.test.js`)
- **Invariant:** Uses exact BigInt Newton-Raphson integer square root (sqrtBigInt) scaled by 2^96 to prevent floating-point slippage distortion.
- **Invariant:** Pool initialization price stays strictly within Uniswap V3 MIN_SQRT_RATIO..MAX_SQRT_RATIO.

### `ALG-TOK-05` — Sovereign 3D Real-Estate Collection Registry & NFT Ownership
- **Source:** [`contracts-sovereign-assets/Ariyana tower/AriyanaTower.sol#L58-L93`](https://github.com/WORLD-OF-METARANG/contracts-sovereign-assets/blob/main/Ariyana%20tower/AriyanaTower.sol#L58-L93) (`addCollection`)
- **SHA-256 AST Fingerprint:** `a0ac6f4df9ac7f6fef74c69adc5d9f47a7aa6890bddb0b9b357df7592c2096e1`
- **Test Coverage:** `covered` (`The Aryana Island/lib/forge-std/test/CommonBase.t.sol`, `The Aryana Island/lib/forge-std/test/Config.t.sol`, `The Aryana Island/lib/forge-std/test/LibVariable.t.sol`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Every floor/unit NFT collection maps uniquely to a verified sovereign real-estate contract address.

### `ALG-TOK-06` — VOD Sovereign Land Feature Pricing & Valuation Engine
- **Source:** [`core-microservices/services/features-service/internal/service/feature_pricing_service.go#L44-L110`](https://github.com/WORLD-OF-METARANG/core-microservices/blob/main/services/features-service/internal/service/feature_pricing_service.go#L44-L110) (`UpdateFeaturePricing`)
- **SHA-256 AST Fingerprint:** `b5123fdf7b2cfd2ed69239124d552c7d55be9da517b9b855cbe3169c971dde88`
- **Test Coverage:** `covered` (`tests/features-service/internal/service/feature_pricing_service_test.go`, `tests/features-service/internal/service/feature_service_my_features_test.go`, `tests/features-service/internal/service/map_pricing_feature_sqlmock_test.go`)
- **Invariant:** Feature pricing updates enforce ownership, non-negative bounds, and atomic persistence before trade execution.

### `ALG-TOK-07` — Commercial Citizen Income & Spending Bucket Aggregator
- **Source:** [`core-microservices/services/commercial-service/internal/service/income_spending_calculator.go#L60-L70`](https://github.com/WORLD-OF-METARANG/core-microservices/blob/main/services/commercial-service/internal/service/income_spending_calculator.go#L60-L70) (`CalcIncomeBuckets`)
- **SHA-256 AST Fingerprint:** `1a348c9a9330de31df54afdf971be3a4c71a75f5af376529f4fad190b44fc769`
- **Test Coverage:** `covered` (`tests/commercial-service/internal/service/income_spending_calculator_test.go`)
- **Invariant:** Bucket totals sum deterministically to total wallet transaction deltas without double-counting.

### `ALG-TOK-08` — 3D Marketplace Cart Pricing & Checkout Orchestration
- **Source:** [`shop-3d-api/app/Services/CheckoutService.php#L16-L16`](https://github.com/WORLD-OF-METARANG/shop-3d-api/blob/main/app/Services/CheckoutService.php#L16-L16) (`class CheckoutService`)
- **SHA-256 AST Fingerprint:** `9c738a685bc7e0a686c637ecf7d79fd13f22ce0633e877c0c24f3e39aa70f705`
- **Test Coverage:** `covered` (`tests/Feature/Api/CheckoutTest.php`, `tests/Unit/FinalCoverageGapsTest.php`, `tests/Unit/Services/CheckoutServiceTest.php`)
- **Invariant:** Order total is recomputed server-side from authoritative catalog prices before payment dispatch.

### `ALG-TOK-09` — Frontend 3D Store Multi-Step Checkout State Machine
- **Source:** [`shop-3d-web/components/checkout/CheckoutFlow.tsx#L161-L250`](https://github.com/WORLD-OF-METARANG/shop-3d-web/blob/main/components/checkout/CheckoutFlow.tsx#L161-L250) (`CheckoutFlow`)
- **SHA-256 AST Fingerprint:** `bc3663511ee03693b3bbf3909ae47014b7d91de37bcfa1568a9d0d92cd7678d0`
- **Test Coverage:** `covered` (`e2e/admin.spec.ts`, `e2e/auth.spec.ts`, `e2e/cart.spec.ts`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Prevents duplicate order submission via deterministic checkout step transitions.

### `ALG-TOK-10` — Arbitrum ABI Registry Compiler & SHA-256 Parity Digester
- **Source:** [`blockchain-abi/scripts/build-abi-registry.mjs#L38-L91`](https://github.com/WORLD-OF-METARANG/blockchain-abi/blob/main/scripts/build-abi-registry.mjs#L38-L91) (`compileRegistry`)
- **SHA-256 AST Fingerprint:** `a7bd814f3ef59aff3cf4e081a499d075b4f5d4700e509e317b3dedcbc85a44b3`
- **Test Coverage:** `covered` (`tests/abi-pipeline.test.mjs`, `core-algorithms/tests/test_registry_freshness_and_coverage.py`)
- **Invariant:** Produces deterministic SHA-256 checksums for every compiled Arbitrum contract ABI.
