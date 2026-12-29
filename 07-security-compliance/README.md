# 07 — Security, Zero-Trust Auth & Edge Quota Shields (`ALG-SEC-01..11`)

<div dir="rtl">
<strong>۰۷ — الگوریتم‌های امنیت سایبری، رمزنگاری Ed25519، ضدتکرار وبهوک و سپر نرخ لبه</strong><br/>
تضمین‌های ریاضی احراز هویت زمان-ثابت،transport سطح QUIC/HTTP3 بدون 0-RTT و محدودساز نرخ Fail-Closed.
</div>

## 1. Cryptographic & Fail-Closed Security Invariants

1. **Webhook HMAC-SHA256 & Replay Window (`ALG-SEC-01`, `ALG-SEC-06`, `ALG-SEC-10`):**
   - Accepts payload $P$ at timestamp $t$ iff $|t_{\text{now}} - t| \le \Delta_{\max}$, nonce $n \notin \mathcal{N}_{\text{seen}}$, and $\text{ct\_eq}(\text{HMAC}_{K}(t \mathbin{\|} P), \sigma) = \text{true}$.
2. **Ed25519 Passport JWT & Client Entropy (`ALG-SEC-03`, `ALG-SEC-09`):**
   - Enforces strict `alg == EdDSA` header pinning (`alg=none` / symmetric downgrade rejected) and uniform registration password/identity entropy checks (`ALG-SEC-09`).
3. **QUIC/HTTP3 Zero-0RTT & Fail-Closed Edge Rate Limiting (`ALG-SEC-04`, `ALG-SEC-08`):**
   - Enforces TLS 1.3 + dual-hop mTLS with `allow_0rtt = false` (`ALG-SEC-04`).
   - Separates `public` and `internal_agent` caller quota buckets (`ALG-SEC-08`), failing closed whenever parsed limit $L \le 0$, $\neg\text{isfinite}(L)$, or window counter $c \ge L$.
4. **Canonical RTL Dark-Mode Design Token Integrity (`ALG-SEC-11`):**
   - Locks `#090D16` dark surface and WCAG AA contrast ratios across RTL (`fa`, `ar`) and LTR locales.

## 2. Complexity Bounds & Catalog Cross-References
- **Time / Space Complexity:** $O(|P|)$ constant-time MAC verification; $O(1)$ per fixed-window quota check.
- **Catalog Dossier:** [`catalog/security-crypto-and-networking/README.md`](../catalog/security-crypto-and-networking/README.md)
