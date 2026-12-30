# Learning route · When can an unbiased quantum mean estimate have finite variance?

## From the source to the problem

Use Yassine Hamoudi’s [*Quantum Algorithms for the Monte Carlo Method*](https://yassine-hamoudi.github.io/files/other/PhDthesis.pdf#page=28), Université de Paris doctoral thesis (2021), §§3.2–3.3 and 4.2. The marked probability in Theorem 3.2.1 becomes our shell mass q. Each rotation preserves the normalized good direction. Theorem 3.2.3 assumes positive mass. Ask how a clock can enforce that promise without knowing q. Theorem 3.3.1 gives a probability guarantee, while the [sampling lemma](../science/positive-reading.md) needs an exact zero and a gap above it. For a two-site clock a positive reading has probability q and the multiplier is one. Longer clocks separate these two roles.

### Further reading on the scalar construction

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition.

Use §§5.2, 6.1.3 and 6.3 to view a success probability as a rotation on a two-dimensional subspace. In our notation the cosine of the product-of-reflections eigenphase is 1−2a. The measurement uses a sine basis and a calibrated cosine because exact unbiasedness matters even on very rare events. For example, at d=2 the clock is Bernoulli. Only growing clocks supply the needed reduction in second moment.

## Thirty milestones

The first stage translates amplitudes and moments into one bounded-shell estimator. The remaining argument must match its cost against every stopping rule. The first 11 build the background. The remaining 19 develop the argument. Read each step after the one above it. The links give the derivations and any additional dependencies.

### Background and preliminaries

**M01 · What is supplied?** Distinguish reversible sampling from a classical list of probabilities. [Exact mean, variance and oracle access](../science/model.md)

**M02 · Where is X stored?** Read a value label even when garbage is present. [Exact mean, variance and oracle access](../science/model.md)

**M03 · What moment is controlled?** Center on the unknown input mean. [Exact mean, variance and oracle access](../science/model.md)

**M04 · What does unbiasedness fix?** Require an exact first moment for every oracle. [Exact mean, variance and oracle access](../science/model.md)

**M05 · Which variance matters?** Separate the output error from the input tail. [Exact mean, variance and oracle access](../science/model.md)

**M06 · What is a query?** Charge both directions and count random stopping in expectation. [Exact mean, variance and oracle access](../science/model.md)

**M07 · How is a bounded function encoded?** Rotate a good flag conditional on the value. [Exact mean, variance and oracle access](../science/model.md)

**M08 · Which angle contains the answer?** Resolve the product of two reflections on its plane. [Exact mean, variance and oracle access](../science/model.md)

**M09 · Why use a sine state?** Use the path eigenvectors and zero boundaries. [Exact mean, variance and oracle access](../science/model.md)

**M10 · How does calibration work?** Remove the cosine attenuation from the mean. [Exact mean, variance and oracle access](../science/model.md)

**M11 · Which variance bound is essential?** Recover the factor a that vanishes on empty shells and relate the first positive reading to the chance of starting [conditional search](../science/positive-reading.md). [Exact mean, variance and oracle access](../science/model.md)

### Narrative and innovation

**M12 · Why center before partitioning?** Avoid charging for the unknown mean. [Estimating all scales without scanning the tail](../science/construction.md)

**M13 · Why five pilots?** Obtain a finite second moment of the conditional p-moment. [Estimating all scales without scanning the tail](../science/construction.md)

**M14 · What is a shell mass?** Include the probability in the restricted moment. [Estimating all scales without scanning the tail](../science/construction.md)

**M15 · How do signed contributions work?** Subtract two independently estimated nonnegative means. [Estimating all scales without scanning the tail](../science/construction.md)

**M16 · How expensive is the head?** Balance the clock depth against the shell variance. [Estimating all scales without scanning the tail](../science/construction.md)

**M17 · Where should the tail begin?** Set the largest head scale from the desired tolerance. [Estimating all scales without scanning the tail](../science/construction.md)

**M18 · How can one draw estimate a sum?** Invert the selection probability. [Estimating all scales without scanning the tail](../science/construction.md)

**M19 · Why do squared means matter?** Bound both pieces of the random correction moment. [Estimating all scales without scanning the tail](../science/construction.md)

**M20 · When is the expected cost finite?** Evaluate the geometric exponent 2−3p/2. [Estimating all scales without scanning the tail](../science/construction.md)

**M21 · Why is there no extra pilot variance?** Condition the complete estimate on the median. [Estimating all scales without scanning the tail](../science/construction.md)

**M22 · How can alternatives share a null?** Use the same register for all rare rotations. [Why every stopping rule pays on the same zero sampler](../science/proof.md)

**M23 · What output separation follows?** Apply Cauchy to the square-root densities. [Why every stopping rule pays on the same zero sampler](../science/proof.md)

**M24 · How much can a late query change?** Bound its hybrid term by the active norm. [Why every stopping rule pays on the same zero sampler](../science/proof.md)

**M25 · How is eventual stopping handled?** Compare unfinished masses before replacing the tail. [Why every stopping rule pays on the same zero sampler](../science/proof.md)

**M26 · Why price each query scale?** Multiply squared distance by its natural stopping horizon. [Why every stopping rule pays on the same zero sampler](../science/proof.md)

**M27 · Can the same null cost pay repeatedly?** Bound shifted block contributions in Euclidean norm. [Why every stopping rule pays on the same zero sampler](../science/proof.md)

**M28 · What happens exactly at 4/3?** Sum constant costs over growing alphabets. [Why every stopping rule pays on the same zero sampler](../science/proof.md)

**M29 · Which term gives the attainable rate?** Evaluate the first large alternative above threshold. [Why every stopping rule pays on the same zero sampler](../science/proof.md)

**M30 · What is the sharp scope?** Compare the scalar optimum with the [vector threshold](../science/positive-reading.md#the-vector-threshold). Explain why the obstruction survives embedding and why the scalar precision exponent can change. [Why every stopping rule pays on the same zero sampler](../science/proof.md)

[Overview](../README.md) · [Research sources](../references/RELATED_WORK.md) · [Finite checks](../verification/check.py)
