"""Exact global nonnegativity for rational second-order linear recurrences."""

from fractions import Fraction

__all__ = ["nonnegative", "interleaved_nonnegative"]


def _exact(x):
    if type(x) not in (int, Fraction):
        raise TypeError("expected an int or fractions.Fraction")
    return x


def nonnegative(recent, lagged, x0, x1):
    """Are all terms >= 0 for x[n+2] = recent*x[n+1] + lagged*x[n]?

    Arguments must be ints or Fractions. The decision uses exact arithmetic;
    it does not search a prefix or approximate characteristic roots.
    """
    a, b, x, y = map(_exact, (recent, lagged, x0, x1))
    if x < 0 or y < 0:
        return False
    if x == y == 0:
        return True
    if a >= 0 and b >= 0:
        return True
    # Determinant of the first two consecutive state vectors, up to sign.
    det = y*y - x*(a*y + b*x)
    if a < 0:
        # A negative dominant mode must cancel exactly.
        return b >= 0 and det == 0
    # Here b < 0. The roots must be real, then the initial state must lie
    # on or above the lower-root ray. No division, even at x == 0.
    return a*a + 4*b >= 0 and (2*y >= a*x or det <= 0)


def interleaved_nonnegative(recent, lagged, initial):
    """Test x[n+2m] = recent*x[n+m] + lagged*x[n] given exactly 2m terms.

    The stride m is inferred from the nonempty, even-length initial sequence.
    All entries are validated before short-circuiting the sign tests.
    """
    a, b = _exact(recent), _exact(lagged)
    v = tuple(map(_exact, initial))
    if not v or len(v) % 2:
        raise ValueError("need a positive even number of initial terms")
    m = len(v) // 2
    return all(nonnegative(a, b, v[i], v[m+i]) for i in range(m))
