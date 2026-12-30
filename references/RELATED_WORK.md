# Sources and scope

## Dependencies and comparison

- Luo, Liu, Allcock, Zhang and Lui, [Quantum Speedups for Stochastic Optimization with Heavy-Tailed Noise](https://arxiv.org/abs/2607.25492), Problems 3.1–3.2 and Section 3.2. Unbiasedness with a p-th error moment is a weaker tail requirement when p is below two.
- J. Blanchet, M. Szegedy and G. Wang, [Quadratic Speed-up in Infinite Variance Quantum Monte Carlo](https://arxiv.org/abs/2401.07497). A tolerance guarantee alone does not bound the variance of an unbiased output.
- [Quantum Heavy-Tail Debiasing](https://github.com/GoGoKo699/Quantum-Heavy-Tail-Debiasing/tree/6aac743a73a32ae691ff7611ac38919729a9aad6) develops randomized scales for p-th moment control. [Bounded Unbiased Amplitude Estimation](https://github.com/GoGoKo699/Bounded-Unbiased-Amplitude-Estimation/blob/231feac78ac96e59fd95b4bb678fecea9652e6ab/science/variance-proof.md) supplies the exact sine clock and its amplitude-sensitive variance.

The added ingredients here are the tail allocation for a second output moment and the common-null summation over stopping times. Neither the sine clock nor multilevel randomization is introduced here.

## Estimating a vector contribution

[Brassard, Høyer, Mosca and Tapp, Theorem 3](https://arxiv.org/pdf/quant-ph/0005055#page=8) treat amplification with unknown positive probability. [Senge, §10.31.3](https://arxiv.org/abs/2612.01141v1) already uses amplification and conditional averaging in a bounded-error algorithm. The [vector centering lemma](https://github.com/GoGoKo699/Quantum-Heavy-Tail-Debiasing/blob/6aac743a73a32ae691ff7611ac38919729a9aad6/science/debiasing.md#a-robust-sample-center) controls the effect of an unknown mean. Here the first spectral gap of the inherited clock lets us start exact conditional search safely, keep the reading as its weight and bound all trials together. This yields the [vector threshold](../science/positive-reading.md).

## Educational source

Yassine Hamoudi, [*Quantum Algorithms for the Monte Carlo Method*](https://yassine-hamoudi.github.io/files/other/PhDthesis.pdf), doctoral thesis, Université de Paris, 2021. Sections 3.2–3.3 and 4.2 cover amplification, probability estimation and access. For the original scalar route see also

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition. See the [bridge](../learning/README.md) for the sections and notation.

[Overview](../README.md) · [Exact mean, variance and oracle access](../science/model.md)
