# When can an unbiased quantum mean estimate have finite variance?

A reversible quantum sampler outputs a real X with unknown mean μ and E|X−μ|ᵖ ≤ 1, where 1 < p < 2. Each instance has finite support, with no common bound on its range. We require **exact unbiasedness** and a uniform bound ε² on the output variance.

| Moment exponent | Worst-case expected calls |
|---|---|
| 4/3 < p < 2 | Θ(ε^(−p/(2p−2))) as ε tends to zero |
| p = 4/3 | Unbounded, with a logarithmic obstruction in the range |
| 1 < p < 4/3 | Unbounded, with a polynomial obstruction in the range |

Measure five pilot samples and center on their median. Estimate the smaller dyadic magnitude shells separately. Draw one larger shell and divide its estimated contribution by its selection probability. A quantum sine clock suppresses the second moment of the correction enough for finite expected cost precisely above 4/3.

Both preparations and inverses count. The cost is an expectation with potentially unbounded stopping time. Ideal value arithmetic and exact rotations are assumed. The threshold need not apply to a biased estimate or to a guarantee only on the p-th error moment.

## Read the argument

1. [Exact mean, variance and oracle access](science/model.md)
2. [Estimating all scales without scanning the tail](science/construction.md)
3. [Why every stopping rule pays on the same zero sampler](science/proof.md)

[Learning route and 30 milestones](learning/README.md) · [Sources and scope](references/RELATED_WORK.md) · [Reading guide](llms.txt)

## Reproduce the checks

Run [the test program](verification/check.py) from the repository root with Python 3.10 or later and the standard library.

~~~sh
python3 -B verification/check.py
~~~

The test reconstructs the clock distribution, checks zero and unit amplitudes, and compares dyadic cost growth on both sides of 4/3. Finite examples do not certify a stopping-time lower bound.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
