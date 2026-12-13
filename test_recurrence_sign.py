from fractions import Fraction as F
from itertools import product
import unittest

from recurrence_sign import nonnegative, interleaved_nonnegative


class SignTests(unittest.TestCase):
    def test_cone_and_repeated_root(self):
        self.assertTrue(nonnegative(3, -2, 5, 5))
        self.assertFalse(nonnegative(3, -2, 5, 4))
        self.assertTrue(nonnegative(2, -1, 3, 4))
        self.assertFalse(nonnegative(2, -1, 3, 2))
        self.assertTrue(nonnegative(F(3, 2), F(-1, 2), F(1, 3), F(1, 6)))
        self.assertFalse(nonnegative(F(3, 2), F(-1, 2), F(1, 3), F(1, 7)))

    def test_complex_and_negative_dominant(self):
        self.assertFalse(nonnegative(1, -1, 1, 1))
        self.assertTrue(nonnegative(-1, 2, 9, 9))
        self.assertFalse(nonnegative(-1, 2, 9, 10))
        self.assertTrue(nonnegative(-12, 0, 3, 0))
        self.assertFalse(nonnegative(-12, 0, 0, 3))

    def test_zero_and_negative_initials(self):
        self.assertTrue(nonnegative(-5, -7, 0, 0))
        self.assertFalse(nonnegative(1, 1, -1, 0))
        self.assertFalse(nonnegative(1, 1, 0, -1))
        self.assertTrue(nonnegative(0, 1, 0, 5))

    def test_delayed(self):
        for n in (1, 101, 1000, 10000):
            # Closed form 2**n - 2**k is negative first at k=n+1.
            self.assertFalse(nonnegative(3, -2, 2**n - 1, 2**n - 2))

    def test_interleaving(self):
        self.assertTrue(interleaved_nonnegative(3, -2, [5, 3, 5, 4]))
        self.assertFalse(interleaved_nonnegative(3, -2, [5, 3, 5, 2]))
        self.assertTrue(interleaved_nonnegative(1, 1, [0, 1]))

    def test_invalid(self):
        for invalid in (1.0, True, "2", None):
            with self.assertRaises(TypeError):
                nonnegative(1, 1, 0, invalid)
        for invalid in ([], [1], [1, 2, 3]):
            with self.assertRaises(ValueError):
                interleaved_nonnegative(1, 1, invalid)
        with self.assertRaises(TypeError):
            interleaved_nonnegative(1, 1, [-1, 0, 0, 2.0])

    def test_small_grid_against_integer_iteration(self):
        # Regression only: a bounded search is not the decision algorithm.
        count = 0
        for a, b, x, y, d in product(*[range(-5, 6)]*4, range(1, 8)):
            answer = nonnegative(F(a, d), F(b, d), F(x, d), F(y, d))
            # Multiply term k by d**(k+1) for integral iteration.
            p, q = x, d*y
            for _ in range(128):
                if p < 0:
                    break
                p, q = q, a*q + d*b*p
            else:
                if answer:
                    count += 1
                    continue
                self.fail((a, b, x, y, d))
            self.assertFalse(answer)
            count += 1
        self.assertEqual(count, 102487)


if __name__ == "__main__":
    unittest.main()
