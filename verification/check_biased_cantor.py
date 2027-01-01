"""What if the Cantor digits are biased?"""
from fractions import Fraction as F
from itertools import product
from math import log

weights = []
for word in product((0, 1), repeat=8):
    p = F(1)
    for digit in word:
        p *= F(1, 4) if digit else F(3, 4)
    weights.append(p)
assert sum(weights) == 1
mean = -sum(p*log(p) for p in weights)
var = sum(p*(-log(p)-mean)**2 for p in weights)
assert abs(var-1.5*log(3)**2) < 1e-12
mass = F(0)
for n, p in enumerate(sorted(weights, reverse=True), 1):
    mass += p
    if mass >= F(9, 10):
        break
print("Variance", var, "prefixes for 90%", n, "out of", len(weights))
print("OK")
