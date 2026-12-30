# Reproduce the finite checks

Use Python 3.11 or later from the repository root. The script uses the standard library.

~~~sh
python3 verification/check.py
python3 verification/check_trigger.py
~~~

The [positive-reading test](check_trigger.py) reconstructs 60 sine laws using a zero-phase subtraction that preserves very small positive amplitudes. It charges one direct trial and three random Grover attempts per scale until success, with a bound on the unresolved cost tail. The mean cost of a uniform attempt at scale K is K. Direct reflections check the relative weights of two unequal marked vectors in 96 cases. The largest estimated extra cost per clock site on this grid is 0.636207. The [sampling lemma](../science/positive-reading.md) supplies the uniform bound.

The [executable checks](check.py) test finite cases. The [proof](../science/proof.md) supplies the general argument. See the [overview](../README.md) for the physical scope.
