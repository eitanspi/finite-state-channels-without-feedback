"""Verify the fair-selector noisy POST cone inequalities in exact arithmetic."""
from fractions import Fraction
from math import log2

GRID_SIZE = 64
DENOMINATOR = 100_000


def bracket(k):
    n = GRID_SIZE
    power = 2 * n**2
    numerator = (n + k)**((n + k) * (2*n - k)) * (n - k)**((n - k) * (2*n - k))
    denominator = (2*n)**power * k**(k * (n - k)) * (2*n - k)**((2*n - k) * (n - k))
    center = round(DENOMINATOR * 2**((log2(numerator) - log2(denominator)) / power))
    value = DENOMINATOR**power * numerator
    if not (center - 1)**power * denominator < value < (center + 1)**power * denominator:
        raise ValueError(f"Invalid rational bracket at grid index {k}")
    return Fraction(center - 1, DENOMINATOR), Fraction(center + 1, DENOMINATOR)


brackets = [bracket(k) for k in range(GRID_SIZE + 1)]
lower_half = []
lower_two = []
upper_half = []
for k in range(GRID_SIZE):
    left, right = Fraction(k, GRID_SIZE), Fraction(k + 1, GRID_SIZE)
    lower, upper = brackets[k][0], brackets[k+1][1]
    reflected_lower = brackets[GRID_SIZE - k - 1][0]
    reflected_upper = brackets[GRID_SIZE - k][1]
    lower_half.append((2 - right) * lower - right * reflected_upper / 2)
    lower_two.append((2 - right) * lower - 2 * right * reflected_upper)
    upper_half.append((2 - left) * upper - left * reflected_lower / 2)

bounds = min(lower_half), min(lower_two), max(upper_half)
claimed = Fraction(1249949, 2560000), Fraction(80531, 320000), Fraction(11425193, 12800000)
if bounds != claimed:
    raise ValueError(f"Computed bounds differ from the manuscript: {bounds}")
if not (bounds[0] > Fraction(7, 16) and bounds[1] > Fraction(1, 4) and bounds[2] < 1):
    raise ValueError(f"Cone inequalities failed: {bounds}")
print("Certified all 64 intervals:", *(str(bound) for bound in bounds))
