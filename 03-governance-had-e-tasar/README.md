# 03 — Governance, Had-e-Tasar & Multi-Arbiter Quorum (`ALG-DAO-01..07`)

<div dir="rtl">
<strong>۰۳ — مشخصات ریاضی حاکمیت دائو، حد تأثیر (Had-e-Tasar) و شورای داوری ۵گانه</strong><br/>
فرمولاسیون کاهش تصاعدی قدرت رأی نهنگ‌ها، تشخیص تبانی خوشه‌ای و اجماع قطعی ۵ داور حاکمیتی.
</div>

## 1. Had-e-Tasar Progressive Vote Decay & Anti-Collusion (`SEC-CA-02`)

1. **Progressive Influence Decay (`ALG-DAO-01` — `computeProgressiveVoteImpact`):**
   - For raw stake $s \ge 0$, burn commitment ratio $b \in [0, 1]$, and influence ceiling $C_{\max} > 0$:
   $$I(s, b) = \min\!\left(C_{\max},\ \sqrt{s} \cdot \left(1 + \frac{b}{2}\right) \cdot e^{-\lambda \cdot \max(0, s - s_{\text{knee}})}\right)$$
   - **Sub-Linearity & Non-Negativity:** $0 \le I(s, b) \le C_{\max}$, preventing single-whale plutocratic capture while rewarding verified Soulbound burn commitment.
2. **Cluster Collusion Risk Score (`ALG-DAO-02` — `evaluateCollusionRiskScore`):**
   - Combines ballot overlap Jaccard index $J(A, B) = \frac{|V_A \cap V_B|}{|V_A \cup V_B|}$ with temporal burst correlation $\tau \in [0, 1]$:
   $$R_{\text{collusion}} = \text{clamp}_{[0, 1]}\!\left(0.65 \cdot J(A, B) + 0.35 \cdot \tau\right)$$
   - Clusters exceeding threshold $\theta_{\text{flag}} = 0.75$ trigger automatic quarantine before quorum tallying.
3. **5-Arbiter Constitutional Quorum (`ALG-DAO-04..07`):**
   - Requires unanimous `5/5` domain arbiter approval (`0` active vetoes) across `task-hub`, `repo-topology`, `shared-contracts`, `code-graph`, and `audit-engine`.

## 2. Complexity Bounds & Reference Proofs
- **Time / Space Complexity:** $O(1)$ per ballot impact evaluation; $O(|V_A| + |V_B|)$ per pairwise collusion check (`scripts/had_e_tasar_and_spatial_models.py`).
- **Catalog Dossier:** [`catalog/consensus-and-dao/README.md`](../catalog/consensus-and-dao/README.md)
