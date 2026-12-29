"""Rational interval checks for the two binary POST examples."""
from fractions import Fraction as F


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = self.lo if hi is None else F(hi)

    def __add__(self, other):
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return Interval(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other):
        ends = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(ends), max(ends))

    def __truediv__(self, other):
        assert other.lo > 0
        return self * Interval(1/other.hi, 1/other.lo)


def root(value, degree):
    """Enclose a nonnegative rational root by bisection."""
    left, right = F(0), max(F(1), value)
    for _ in range(65):
        center = (left + right) / 2
        if center**degree <= value:
            left = center
        else:
            right = center
    return Interval(left, right)


def matvec(matrix, vec):
    return [a*vec[0] + b*vec[1] for a, b in matrix]


def setup(c, upper_right):
    one, two, four = Interval(1), Interval(2), Interval(4)
    discriminant = (one-c)*(one-c) + four*upper_right*c
    square_root = Interval(root(discriminant.lo, 2).lo, root(discriminant.hi, 2).hi)
    rho = (one + c + square_root) / two
    return rho, [one, (rho-one)/upper_right]


def transform(base, rho, z):
    return [[base[j][y] * z[y] / (rho*z[j]) for y in range(2)] for j in range(2)]


one, zero = Interval(1), Interval(0)
c = root(F(27, 256), 4)
rho, z = setup(c, Interval(F(1, 4)))
up = Interval(F(1, 4))*z[1]/rho
down = c/(rho*z[1])
pi = [down/(up+down), up/(up+down)]
m1 = transform([[zero, Interval(F(1, 2))],
                [Interval(F(-1, 2))*c, Interval(F(3, 2))*c]], rho, z)
v1 = matvec(m1, [one, one])
v2 = matvec(m1, v1)
a1 = pi[0]*v1[0] + pi[1]*v1[1]
a2 = pi[0]*v2[0] + pi[1]*v2[1]
delta = a2-a1*a1
assert F("0.026") < delta.lo and delta.hi < F("0.027")

c = root(F(3**3 * 5**5, 8**8), 8)
b = Interval(F(27, 256))
rho, z = setup(c, b)
up = b*z[1]/rho
down = c/(rho*z[1])
assert 0 < up.lo and up.hi < F(1, 4)
assert F(3, 8) < down.lo and down.hi < F(5, 8)
m0 = transform([[one, Interval(-3)*b],
                [Interval(F(5, 2))*c, Interval(F(-3, 2))*c]], rho, z)
m1 = transform([[zero, Interval(4)*b],
                [Interval(F(-3, 2))*c, Interval(F(5, 2))*c]], rho, z)
value = [one, one]
for matrix in (m1, m1, m0, m1):
    value = matvec(matrix, value)
assert F("-0.0044") < value[1].lo and value[1].hi < F("-0.0043")
print("Certified both binary POST examples.")
