# Estimating all scales without scanning the tail

Take a design tolerance η in (0,1). We first bound the variance by Cₚη², then take η to be a sufficiently small fixed multiple of ε. Use a median M of five independent samples. For s ≥ 1, the chance |M−μ| exceeds s is at most 10s^(−3p), since some three samples must be that far away. Consequently E|M−μ|^(2p) is bounded by a constant. With X fresh and Z=X−M, condition on M and set Aₚ=E(|Z|ᵖ given M). The elementary inequality for the p-th power of a sum gives E Aₚ²=Oₚ(1).

Use the central shell |Z| ≤ 1 and the shells B/2 < |Z| ≤ B for dyadic B=2,4,8,… . Let m_B be the conditional p-th moment on shell B, including its probability. On that shell separately estimate the means of the positive and negative parts of Z divided by B, assigning zero elsewhere. Subtract the independent clock outputs and multiply by B. The resulting V_B is conditionally unbiased for the shell mean and obeys

    |E V_B| ≤ 2^(p−1) m_B B^(1−p),
    Var V_B ≤ C m_B B^(2−p)/d².

Indeed |Z| ≤ |Z|ᵖ (B/2)^(1−p) there, and the two flag probabilities sum to the shell absolute mean divided by B. The central shell has variance O(1/d²) by the same clock at scale one.

## Head

Take B₀ the first power of two at least η^(−1/(p−1)). For each shell up to B₀ including the central shell use a fresh clock pair with d=max(2,ceil(B^(1−p/2)/η)), assigning B=1 at the center. Their conditional variances sum to O(η²(1+Aₚ)). The geometric series of calls costs Oₚ(η^(−p/(2p−2))) because p < 2.

## Tail

Choose exactly one B=B₀ 2ʲ, j ≥ 1, with probability π_B=(1−r)r^(j−1), where r=2^(−2(p−1)). Use d=ceil(B^(p/2)) and return V_B/π_B for that component. Its conditional mean sums all tail means. Its second moment is bounded by

    Σ E(V_B²)/π_B ≤ Cₚ B₀^(2−2p) Σ (m_B + m_B²)
                     ≤ Cₚ η² (Aₚ + Aₚ²).

The first inequality uses the variance bound and the squared mean separately. Finite support makes the mean identity immediate even if the chosen shell lies beyond the actual range. The expected tail query cost has order

    B₀^(p/2) Σ_{j≥1} 2^{j(2−3p/2)}.

This converges exactly when p > 4/3. For a known value bound |X| ≤ R one can skip shells entirely beyond 2R, returning zero on those draws without changing their probabilities. At the threshold the sum then grows at most logarithmically in R for fixed η.

Finally return M plus the head and tail estimates, using independent randomness conditional on M. The total conditional mean is always μ. Thus the law of total variance adds no pilot-mean term, and averaging the bounds proves the guarantee.

---

[Exact mean, variance and oracle access](model.md) · [Why every stopping rule pays on the same zero sampler](proof.md) · [References](../references/RELATED_WORK.md)
