"""Exact verification of the Bessel kernel in RESULT.md. Standard library only."""

from fractions import Fraction
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Run the verifier with Python assertions enabled.")

# Include horizontal red unit pairs and empty rows for the soft inequality.
row_minima = [None] * 9
for row in range(256):
    m = row.bit_count()
    pairs = [(row & (row << j)).bit_count() for j in range(8)]
    weight = 12 * pairs[1] + pairs[2] + pairs[6] + pairs[7] - 5 * sum(pairs[3:6])
    if row_minima[m] is None or weight < row_minima[m]:
        row_minima[m] = weight
assert row_minima == [0, 0, -5, -9, -12, -9, 6, 22, 33]
for a in range(9):
    for b in range(9):
        penalty = 24 * (int(a == 0) + int(b == 0))
        assert 7 * a * b - 3 * (a + b) + row_minima[a] + row_minima[b] + penalty >= 0

# Squared distances and coefficients. The two rows each have eight points.
coeff = {0: -48, 1: -159, 4: -144}
for shift in range(-7, 8):
    square = shift * shift + shift + 1
    coeff[square] = coeff.get(square, 0) + 7 * (8 - abs(shift))
for lag in (2, 3, 4, 5, 6, 7):
    weight = -5 if 3 <= lag <= 5 else 1
    coeff[lag * lag] = coeff.get(lag * lag, 0) + 2 * (8 - lag) * weight

T = 100
scale = 1 << 40
terms = 1200
subdivision = 4096
target = Fraction(-24, 5)
positive_radii = [(q, b) for q, b in sorted(coeff.items()) if q]

# q^(1/4) >= floor(16 q^(1/4))/16. The large-argument bound is
# |J_0(t sqrt(q))| <= (5/6) / (sqrt(t) q^(1/4)).
tail_amplitude = sum(
    Fraction(16 * abs(b), isqrt(isqrt(16**4 * q))) for q, b in positive_radii
)
tail_upper = coeff[0] + Fraction(5, 6 * isqrt(T)) * tail_amplitude
assert tail_upper < target

# For 0 <= t <= T, truncate the J_0 power series before index 'terms'.
# From that index the absolute summands decrease. Bound the sum of the
# remainders by the sum of their first omitted terms.
base = T * T // 4
max_square = max(coeff)
assert max_square * base < (terms + 1) ** 2
assert (scale * sum(abs(b) for _, b in positive_radii)
        * (max_square * base) ** terms < factorial(terms) ** 2)

# In x=(t/T)^2 all powers lie in [0,1]. Floor each scaled coefficient.
# The potential loss in each coefficient is strictly less than one unit.
polynomial = []
powers = [1] * len(positive_radii)
denominator = 1
for j in range(terms):
    numerator = sum(b * v for (_, b), v in zip(positive_radii, powers))
    if j == 0:
        numerator += coeff[0]
    coefficient = (-1) ** j * scale * numerator // denominator
    polynomial.append(coefficient)
    powers = [v * q * base for (q, _), v in zip(positive_radii, powers)]
    denominator *= (j + 1) ** 2

# Use |J_0'| < 2/3 and an integral upper bound for each square root.
lipschitz = sum(abs(b) * (1 + isqrt(q - 1)) for q, b in positive_radii)
lipschitz = (2 * lipschitz + 2) // 3
grid_denominator = (2 * subdivision * T) ** 2
stack = [(0, subdivision * T)]
leaves = 0
smallest = subdivision * T
while stack:
    left, right = stack.pop()
    # The midpoint is t=(left+right)/(2*subdivision).
    x_numerator = (left + right) ** 2
    value = 0
    for coefficient in reversed(polynomial):
        value = coefficient + value * x_numerator // grid_denominator

    # Flooring Horner's operations costs < terms further units because x<=1.
    # Add one further unit for the analytic truncation error.
    upper = value + 2 * terms + 1
    width = right - left
    if (upper - target * scale) * 2 * subdivision + lipschitz * width * scale <= 0:
        leaves += 1
        smallest = min(smallest, width)
        continue
    assert width > 1, (left, right, "unverified interval")
    middle = (left + right) // 2
    stack.extend(((left, middle), (middle, right)))

# E[L] >= -12*14*C(1) - 2*24*b_8. Combine the kernel bound with
# 1 <= 8*p - C(1) - 6*C(2) + b_8.
scale_for_density = 8 / (-target)
soft_coefficients = (
    scale_for_density * (159 + 12 * 14) - 1,
    scale_for_density * 144 - 6,
    scale_for_density * 2 * 24 + 1,
)
assert soft_coefficients == (544, 234, 81)
assert -target / 144 == Fraction(1, 30)
kernel_at_zero = sum(coeff.values())
assert kernel_at_zero == -5
assert scale_for_density * (target - kernel_at_zero) == Fraction(1, 3)
assert Fraction(192 + 1, 192 * 81 + 2) == Fraction(193, 15554)

print("coefficients", sorted(coeff.items()))
print("tail upper bound", tail_upper)
print("Lipschitz bound", lipschitz)
print("certified leaves", leaves, "smallest width", Fraction(smallest, subdivision))
print("certified K(t) <=", target, "for every real t >= 0")
print("certified 544*C(1) + 234*C(2) + 81*b_8 >= 1 + p^2/3")
