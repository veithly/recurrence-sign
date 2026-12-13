# recurrence-sign

Decide whether every term of a homogeneous, rational second-order recurrence is
nonnegative. Uses Python 3 standard-library integers and fractions. No numerical
root finding and no search horizon.

```python
from fractions import Fraction as F
from recurrence_sign import nonnegative, interleaved_nonnegative

# x[n+2] = recent*x[n+1] + lagged*x[n]
assert nonnegative(F(3, 2), F(-1, 2), F(1, 3), F(1, 6))
assert not nonnegative(3, -2, 2**10000 - 1, 2**10000 - 2)

# x[n+2m] = recent*x[n+m] + lagged*x[n], m = len(initial)//2
assert interleaved_nonnegative(3, -2, [5, 3, 5, 4])
```

The second example is nonnegative for indices 0 through 10,000 and negative at
10,001. The decision takes a constant number of exact arithmetic operations per
residue class, with bit costs depending on input size. Interleaving runs in
linear time in the number of classes for fixed-size inputs.

Inputs are strictly Python int or fractions.Fraction; bool and float are rejected.
An interleaving requires a finite, nonempty even-length sequence or iterable.
The API is for **nonnegativity**, not strict positivity, and not arbitrary higher-order
or inhomogeneous recurrences. It returns a bool, not the first negative index.

## Criterion

Write a for the recent coefficient, b for the lagged coefficient and x,y for the
initial values. Negative initial values fail, and the zero sequence passes. If
both coefficients are nonnegative, closure suffices. Otherwise let
D = y² − x(ay + bx). For a < 0 the test is b ≥ 0 and D = 0: a larger negative
mode would alternate unless canceled. For a ≥ 0 and b < 0 the roots must be
real, and y must be at least x times the smaller root. This becomes the two tests
a² + 4b ≥ 0 and (2y ≥ ax or D ≤ 0). These tests include the double-root case.
Each residue class of the interleaved recurrence is independent.

## Checks

Run `python3 -B -m unittest -v` in this directory. Tests include a 102,487-input
exact prefix regression, boundary cases and long-delayed failures. The prefix
regression is a cross-check, not the basis for deciding the infinite sequence.
