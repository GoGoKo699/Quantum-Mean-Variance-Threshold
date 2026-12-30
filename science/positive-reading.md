# A positive clock reading pays for an exact conditional sample

How can a scalar clock estimate a vector without estimating every coordinate? Use the clock for the mass of an event. If the reading is positive, draw a fresh vector from that event. A very small probability makes the second operation expensive. The spacing of the clock's first two outcomes controls how often we pay for it.

## The sampling lemma

Let A prepare the finite vector law in the [reversible model](model.md). Let Π mark an event D computed from the label, with unknown probability q. Let V be a known vector function of the label with norm at most B on D. For every integer L ≥ 2 the following procedure uses O(L) expected calls including inverses. Its output U satisfies

    E U = E[V 1_D],
    E‖U‖² ≤ B² (q² + 40 q/L²).

1. Run the [sine clock](model.md#bounded-amplitude-ingredient) with d = L and the indicator of D. Write H for the reading and discard the data registers.
2. At H = 0 return the zero vector immediately.
3. Otherwise draw a fresh label exactly conditional on D by the search below. Return H times V of that label.

No conditioning is imposed on the reported trials. In particular, **H is the multiplier**. Replacing H by one whenever it is positive would estimate the firing probability in place of q.

## Why search can start safely

Write α = π/(L+1) and c = cos α. The clock costs L+1 preparations and L inverses, including the initial preparation. A controlled reflection uses an unconditional inverse, a controlled zero reflection and an unconditional preparation. The event test is reversible arithmetic. Neither oracle needs to be supplied in controlled form.

The readings are (1−cos(jα)/c)/2 for j = 1,…,L. They lie in [0,1], with mean q and variance at most 40 q/L² by the clock identity and tan α ≤ 2α. At q = 0 the reading is exactly zero. At q = 1 it is exactly one. The smallest positive value, at j = 2, is

    h = sin(3α/2) sin(α/2) / c ≥ 3/(L+1)².

Both sine arguments are at most π/2, so use sin x ≥ 2x/π. Consequently

    Pr(H > 0) ≤ min(1, q/h).

For q > 0 the fresh sample in step 3 has the same conditional law for every positive reading. Its conditional first moment times E H gives the required mean. Its squared norm is bounded by B², so the second moment is at most B² E H². For q = 0 both claims follow without defining a conditional law on an empty event.

## Search with no lower bound on q

Use successive window lengths K = 1, 2, 4, … . At each scale first measure one ordinary sample. If needed, make up to three further independent attempts. Each starts from A applied to zero and uses j Grover iterations for a fresh uniform j from 0 through K−1. Measure membership after each attempt and stop at the first success. A trial with j iterations costs j+1 preparations and j inverses. Each scale costs at most 1+3(2K−1) ≤ 6K.

For 0 < q < 1 put θ = arcsin √q. In the plane of the normalized good and bad parts of the prepared state, the good amplitude after j iterations is sin((2j+1)θ). The good vector itself is unchanged up to a scalar. This proves exact conditional sampling, including when the labels have arbitrary garbage. Mixing over the first successful trial preserves that law. For q = 1 the first direct sample succeeds.

If q ≥ 1/2, each random attempt succeeds with probability at least 1/4. Indeed the averaged success probability is

    s_K = 1/2 − sin(4Kθ)/(4K sin(2θ)).

For θ ≥ π/4 write β = π/2−θ. The correction becomes +sin(4Kβ)/(4K sin(2β)). It is nonnegative for 4Kβ ≤ π. Otherwise K sin(2β) ≥ 4Kβ/π > 1. This proves the bound. For 0 < q < 1/2 the same formula gives s_K ≥ 1/4 once K ≥ 1/sin(2θ), reached at K = O(1/√q).

The earlier scales cost O(1/√q) in total. From the first qualifying scale on, the probability of reaching the next one is at most (3/4)³ conditional on reaching this one. Since 2(3/4)³ < 1, doubling still gives finite expected work O(1/√q) and almost sure termination. The cost averaged over the clock is therefore bounded by a constant times

    min(1, q/h) / √q ≤ 1/√h = O(L).

At q = 0 the search cost is zero. A false positive on an empty shell would invalidate the entire stopping argument. This is where ideal exact gates and the discrete zero outcome matter.

## The vector threshold

For a finite vector X with E‖X−μ‖ᵖ ≤ 1 and fixed 1 < p < 2, **uniformly finite expected cost and variance are possible exactly for p > 4/3**, even with unbounded dimension and no common range bound. The [scalar obstruction](proof.md) already applies in one dimension. For sufficiency use the vector [robust center](https://github.com/GoGoKo699/Quantum-Heavy-Tail-Debiasing/blob/6aac743a73a32ae691ff7611ac38919729a9aad6/science/debiasing.md#a-robust-sample-center) Z, whose distance from μ has bounded moment of order 2p.

Condition on Z. Use a central ball of radius 1 and annuli B/2 < ‖X−Z‖ ≤ B for B = 2,4,… . Draw one scale including B = 1 with probability proportional to B^(−2(p−1)). Apply the lemma with V = X−Z, L = max(2,⌈B^(p/2)⌉) and D the selected shell. Divide U by the selection probability. With q_B the conditional mass and m_B = Bᵖ q_B, the summed second moment costs at most a constant times Σ(m_B² + m_B). This has bounded expectation since

    Σ m_B ≤ 1 + 2ᵖ E[‖X−Z‖ᵖ | Z],

and the right side has bounded second moment. Adding Z gives conditional mean μ. The expected work sums as Σ B^(2−3p/2) over powers of two. Independent averaging gives Oₚ(ε⁻²) expected cost for squared error ε² when 0 < ε ≤ 1.

At p = 3/2 the scale probability is 1/(2B) and the cost sum is geometric with ratio 2^(−1/4). [Quantum Heavy-Tail Debiasing](https://github.com/GoGoKo699/Quantum-Heavy-Tail-Debiasing) develops the vector estimator, three-pilot bound, dimension dependence and application. This page supplies the sampling lemma and the threshold argument. The scalar head construction still improves the precision exponent for one coordinate.

[Overview](../README.md) · [Attribution](../references/RELATED_WORK.md) · [Finite tests](../verification/README.md)
