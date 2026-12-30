"""Finite checks of the sine readout, positive trigger and conditional sampler."""
from math import asin, cos, fsum, isclose, pi, sin, sqrt, tan


def trigger(m, p):
    a, phi = pi / (m + 1), 2 * asin(sqrt(p))
    law = []
    for k in range(1, m + 1):
        # Remove the known zero-phase transform before summing. Directly
        # subtracting the k=1 probability from one loses tiny triggers.
        amp = float(k == 1)
        for r in range(1, m + 1):
            t = r * phi
            delta = complex(-2 * sin(t / 2)**2, sin(t))
            amp += 2 * sin(r*a) * sin(k*r*a) * delta / (m + 1)
        law.append(((1 - cos(k*a) / cos(a)) / 2, abs(amp)**2))
    assert abs(fsum(q for z, q in law) - 1) < 1e-12
    assert isclose(fsum(z*q for z, q in law), p, rel_tol=1e-11)
    var = p * (1-p) * tan(a)**2 * (m-1) / (m+1)
    assert isclose(fsum((z-p)**2*q for z, q in law), var,
                   rel_tol=1e-10, abs_tol=1e-26 if p == 1 else 0)
    gap = law[1][0]
    prob = fsum(q for z, q in law if z > 0)
    assert gap >= 3 / (m+1)**2 and prob * gap <= p * (1 + 1e-11)
    return prob


def conditional_cost(p):
    assert 0 < p <= 1
    theta = asin(sqrt(p))
    survive, cost, length, success = 1., 0., 1, p
    for _ in range(150):
        if length <= 32:
            direct = fsum(sin((2*j+1)*theta)**2 for j in range(length)) / length
            assert isclose(success, direct, rel_tol=1e-12)
        cost += survive  # one direct trial
        survive *= 1-p
        for _ in range(3):
            cost += survive * length  # mean of 1 + 2j, counting inverses
            survive *= 1-success
        if p >= .5 or length * sin(2*theta) >= 1:
            assert p >= .5 or success >= .25 - 1e-12
            # Future scales double. Each is reached with ratio at most (3/4)^3.
            tail = survive * (8*length) / (1 - 2*(3/4)**3)
            if tail < 1e-11 * cost:
                return cost + tail
        # Double the uniform Grover window without cancellation at tiny p.
        success += (1 - 2*success) * sin(2*length*theta)**2
        length *= 2
    raise AssertionError("unresolved cost tail")


def check_vectors():
    vectors = [(3, 0), (-1, 3), (1, 0), (0, 0)]
    signs = [-1 if 4 < x*x+y*y <= 16 else 1 for x, y in vectors]
    for p in (.06, .38, .91):
        psi = [sqrt(q) for q in (.2*p, .8*p, .7*(1-p), .3*(1-p))]
        v = psi
        for j in range(32):
            hit = v[0]**2 + v[1]**2
            assert abs(hit - sin((2*j+1)*asin(sqrt(p)))**2) < 1e-12
            assert isclose(v[0]**2 / hit, .2, rel_tol=1e-10)
            marked = [s*x for s, x in zip(signs, v)]
            dot = fsum(x*y for x, y in zip(psi, marked))
            v = [2*dot*x-y for x, y in zip(psi, marked)]


if __name__ == "__main__":
    check_vectors()
    ratios = []
    for m in (2, 3, 7, 16, 31, 64):
        for p in (0., 1e-40, 1e-24, 1e-10, 1/m**2, .1, .49, .5, .9, 1.):
            prob = trigger(m, p)
            if p == 0:
                assert prob == 0
            else:
                assert prob > 0
            extra = prob * conditional_cost(p) if prob else 0
            ratios.append(extra / m)
    assert max(ratios) < 1  # finite grid only
    print(f"{len(ratios)} clock cases, 96 vector checks, "
          f"largest triggered extra calls / clock length (approx.) {max(ratios):.6f}")
