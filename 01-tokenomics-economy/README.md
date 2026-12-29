# 01 — Tokenomics & Economy Mathematical Specifications (`ALG-TOK-01..10`)

<div dir="rtl">
<strong>۰۱ — مشخصات ریاضی توکنومیکس، نقدینگی دیفای و اقتصاد کلان متارنگ</strong><br/>
مرجع رسمی معادلات ریاضی عرضه کل، زمان‌بندی آزادسازی خطی (Vesting)، invariant استخر نقدینگی AMM و ممیزی اتمیک خزانه در اکوسیستم <code>WORLD-OF-METARANG</code>.
</div>

## 1. Canonical Equations & Conservation Invariants

1. **Supply Conservation (`ALG-TOK-01`, `ALG-TOK-02`):**
   - Total minted supply satisfies $\sum_{u} B(u) + B_{\text{treasury}} = S_{\text{total}}$ across every transfer, mint, and burn transition with Solidity `0.8.x` checked integer arithmetic.
2. **Linear Cliff Vesting Schedule (`ALG-TOK-03` — `token-psd/PSD.sol::releasableAmount`):**
   - Let $T$ be total beneficiary allocation, $t_0$ start timestamp, $t_c = t_0 + \Delta_{\text{cliff}}$ cliff boundary, $D$ total duration ($D > 0$), and $R_{\text{claimed}}$ already released tokens:
   $$V(t) = \begin{cases} 0 & t < t_c \\ T & t \ge t_0 + D \\ \left\lfloor \dfrac{T \cdot (t - t_0)}{D} \right\rfloor & t_c \le t < t_0 + D \end{cases}, \qquad A_{\text{releasable}}(t) = \max(0, V(t) - R_{\text{claimed}})$$
   - **Monotonicity & Cap Invariant:** For $t_2 \ge t_1$, $V(t_2) \ge V(t_1)$ and $R_{\text{claimed}} + A_{\text{releasable}}(t) \le T$.
3. **Constant-Product AMM Swap & Slippage Bound (`ALG-TOK-04`):**
   - Post-fee reserve product satisfies $(x + \gamma \Delta x)(y - \Delta y) \ge x \cdot y$ where $\gamma = 1 - f_{\text{bps}}/10000$, enforcing `amountOut >= amountOutMinimum`.
4. **Deterministic ABI Checksum Parity (`ALG-TOK-10`):**
   - Compact JSON serialization produces deterministic SHA-256 digests locked across [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) and [`blockchain-abi`](https://github.com/WORLD-OF-METARANG/blockchain-abi).

## 2. Complexity Bounds & Catalog Cross-References
- **Time / Space Complexity:** $O(1)$ per on-chain vesting/swap evaluation; $O(C)$ for $C$ compiled contract ABIs.
- **Catalog Dossier:** [`catalog/tokenomics-and-defi/README.md`](../catalog/tokenomics-and-defi/README.md) · [`catalog/algorithms-registry.json`](../catalog/algorithms-registry.json)
