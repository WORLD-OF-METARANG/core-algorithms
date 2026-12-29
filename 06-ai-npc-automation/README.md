# 06 — AI NPC, AST Code-Graph & Forensic Observability (`ALG-AI-01..10`)

<div dir="rtl">
<strong>۰۶ — الگوریتم‌های هوش مصنوعی NPC، گراف کد AST و ممیزی ده‌لایه سازمانی</strong><br/>
مشخصات ریاضی پیمایش شعاع انفجار گراف وابستگی، اثرانگشت SHA-256 درخت نحو و امتیازدهی GEO/SEO.
</div>

## 1. Formal Graph & Fingerprint Invariants

1. **Cross-Repository Linker & Bounded BFS Blast Radius (`ALG-AI-01`, `ALG-AI-02`):**
   - Given directed dependency graph $G = (V, E)$ across active repositories and hop budget $h \in [1, 4]$ with node cap $M$, recursive traversal returns $V_{\text{impact}} = \{v \in V : 1 \le d_G(v_0, v) \le h\}$ truncated deterministically at $|V_{\text{impact}}| \le M$.
2. **Normalized SHA-256 AST Fingerprinting (`ALG-AI-10` — `compute_ast_fingerprint`):**
   - Strips line/block comments and collapses lexical whitespace via $\eta(S)$ before computing $\text{SHA256}(\eta(S)) \in [0\text{-}9a\text{-}f]^{64}$, guaranteeing invariance under comment edits and sensitivity to any AST token mutation.
3. **AI NPC Emotion-State Transition & GEO Media Scoring (`ALG-AI-06`, `ALG-AI-07`):**
   - Bounded valence-arousal state vector $e_{t+1} = \text{clamp}_{[-1,1]}(\alpha e_t + (1 - \alpha)\Delta s_t)$ guarantees deterministic dialogue tone without persona drift; GEO/SEO publication scorer ranks bilingual artifacts in $[0, 100]$.
4. **10-Layer Readiness & Topology Edge Extraction (`ALG-AI-03..09`):**
   - Computes weighted readiness $R \in [0, 100]$ dynamically over active fleet cardinality $N = |\text{repo-registry.json}|$ (`AE-HC-02`) and deterministic SHA-256 cross-repo dependency edge IDs (`ALG-AI-08`).

## 2. Complexity Bounds & Catalog Cross-References
- **Time / Space Complexity:** $O(|V| + |E|)$ for linker & snapshot edge extraction; $O(|S|)$ for AST fingerprinting.
- **Catalog Dossier:** [`catalog/ai-graph-and-observability/README.md`](../catalog/ai-graph-and-observability/README.md)
