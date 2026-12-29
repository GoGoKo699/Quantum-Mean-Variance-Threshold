# Exact mean, variance and oracle access

A supplied unitary A prepares a superposition from a fixed zero state. A designated register, when measured in its known basis, has the law of X. Each label encodes its real value. Other registers can contain arbitrary normalized garbage. A and its inverse each cost one call. We allow known gates, classical randomness, adaptive measurements and stopping, and even controlled queries for the lower bound. Count calls until an ordinary classical real number Y is returned. The algorithm terminates almost surely on each instance. Constants may depend on fixed p. We charge neither bit complexity nor storage. There is no assumed memory giving extra access to probabilities.

**Theorem.** Over the union of all finite value alphabets with E|X−μ|ᵖ ≤ 1, require E Y=μ and E(Y−μ)² ≤ ε² on every instance. For 4/3 < p < 2 the infimum of worst-case expected calls has order ε^(−p/(2p−2)) for small ε. For 1 < p ≤ 4/3 no finite uniform expected budget works at any fixed positive ε. The proof allows a different algorithm per known alphabet.

The important word is *uniform*. One can choose the same alphabet containing a zero and many possible rare values. Even if an algorithm always finishes quickly on most observations, all those alternatives tax its query distribution on the same zero input.

## Bounded amplitude ingredient

For a known function g taking values in [0,1], append a flag rotated so the chance of 1 conditional on X equals g(X). Let ψ be the prepared vector, Π the flag projector and a=E g(X). The product of reflections G=(2|ψ⟩⟨ψ|−I)(I−2Π) has cosine 1−2a on the participating plane, by direct decomposition into good and bad components. To implement a controlled reflection about ψ, first unprepare ψ, apply the controlled reflection about zero, then prepare ψ again. Only the middle operation needs control.

For d ≥ 2 set α=π/(d+1) and c=cos α. Prepare clock amplitudes b_r=√(2/(d+1)) sin(rα), for r=1,…,d. Apply G to the data controlled on r ≥ j for each j from 1 to d. Measure the clock in the sine basis with entries √(2/(d+1)) sin(jrα). Report (1−cos(jα)/c)/2. This costs at most 2d+1 sampler calls.

On a G eigenphase θ the clock becomes v_r=b_r exp(irθ). Its measurement is the spectral measurement of I/2 − J/(4c), where J has ones directly above and below the diagonal. With zero boundary amplitudes, b_{r−1}+b_{r+1}=2cb_r. Hence subtracting the true mean a from this operator and applying it to v gives residual

    i sin(θ) exp(irθ) (b_{r−1}−b_{r+1})/(4c).

Its inner product with v vanishes by telescoping. Its squared norm equals

    ((d−1)/(d+1)) tan²(α) a(1−a),

using Σ cos²(rα)=(d−1)/2. Both signs of θ have the same moments. At a=0 or 1 the clock is deterministic. This inherited [sine estimator](../references/RELATED_WORK.md) has variance O(a/d²) with no additive error at a=0.

---

[Overview](../README.md) · [Estimating all scales without scanning the tail](construction.md) · [References](../references/RELATED_WORK.md)
