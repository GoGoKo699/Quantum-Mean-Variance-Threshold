# Why every stopping rule pays on the same zero sampler

Fix an alphabet containing zero and dyadic values B in a finite geometric interval. On the null use the identity oracle starting from zero. On alternative B use a rotation of the zero and B basis vectors putting probability a=B^(−p)/4 on B. This gives mean Δ=B^(1−p)/4 and centered moment at most 2 E|X|ᵖ ≤ 1 by direct evaluation for the two-point law. Every allowed version of the oracle differs in operator norm from its null counterpart by O(B^(−p/2)).

Let P,Q be the eventual output laws under null and alternative. Use H²(P,Q)=∫(√P−√Q)² with a common dominating measure. Factoring Q−P and applying Cauchy to the output value times the sum of square roots gives

    Δ² ≤ H²(P,Q) (4ε²+2Δ²).

For all B ≥ max(2, ε^(−1/(p−1))) this forces H² ≥ c B^(2−2p)/ε².

## A cost-sensitive hybrid

Write u_j for the probability under the null of making a j-th call. Then Σ u_j is the expected null cost. Stop just after T=ceil(B^(p/2)) possible query rounds and subsequent free processing. Keep halted outputs in orthogonal records and leave those branches idle. Purifying the intervening channels and the stopping flags allows a common isometric circuit for this prefix. The difference in final vector norm is at most

    δ_T = (C/T) Σ_{j=1}^T √u_j.

Indeed telescope with a null prefix and alternative suffix. Each oracle difference acts only on the active component of the null vector, whose norm is √u_j. Free processing between calls may be combined into one instrument returning either the next query input or a final answer. No charge is made for the idle rounds.

Replacing unfinished outcomes by a common extra symbol gives Hellinger distance at most δ_T by measurement contraction, or by the reverse triangle inequality on the projected vectors. The square roots of unfinished probabilities differ by at most δ_T. Coupling eventual and truncated answers within each experiment bounds their squared Hellinger distance by twice the unfinished probability. The triangle inequality therefore gives

    H²(P,Q) ≤ C′(δ_T² + u_T).

This step uses no expectation bound on the alternative.

## Summing the scales

For increasing dyadic B, the times T grow geometrically up to rounding. Discard finitely many small B or use a fixed stride of shells so consecutive times have ratio at least 2. Write T_i for these times, T₀=0, and a_i² for Σ u_j on T_{i−1} < j ≤ T_i. Monotonicity yields Σ T_i u_{T_i} ≤ 2Σ u_j. Cauchy within each block gives

    T_i^(−1/2) Σ_{j≤T_i} √u_j ≤ Σ_{h≤i} 2^{−(i−h)/2} a_h.

The squared sum over i is O(Σ a_i²) by the triangle inequality in Euclidean norm applied to the shifted sequences. Multiplying each Hellinger inequality by T_i and summing thus gives

    E₀ calls ≥ cₚ ε^(−2) Σ_B B^(2−3p/2).

Use the first selected B comparable to max(2,ε^(−1/(p−1))). For p > 4/3 that first term gives the matching small-ε power. At equality every selected scale contributes the same amount. Below it the contributions grow. Arbitrarily many such alternatives fit in a single finite register as its range increases. This proves the obstruction even for random stopping and explains why one rare alternative would miss the critical case.

---

[Estimating all scales without scanning the tail](construction.md) · [Learning route](../learning/README.md) · [References](../references/RELATED_WORK.md)
