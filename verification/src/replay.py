"""Finite exact smoke test; PROOF.md provides the argument for all k."""
from math import factorial, isqrt
from dataclasses import dataclass

@dataclass(frozen=True)
class Weight:
    base: int
    power: int

def weight(n):
    k = isqrt(n)
    return Weight(2*k+2, (k+1)**2-1-n)

for k in range(1, 60):
    a, b = k*k, (k+1)**2-1
    w = tuple(weight(n) for n in range(a,b+1))
    assert all(t.base == 2*k+2 and 0 <= t.power <= 2*k for t in w)
    assert w[-1].power == 0
    for ell in range(1,2*k+1):
        assert w[0].base**ell > factorial(ell)
        assert all(w[i].power-w[i+ell].power == ell for i in range(len(w)-ell))
assert all(isqrt(n) == sum(k*k<=n for k in range(1,101)) for n in range(1,10001))
print("Exact block, ratio and visit bound checks passed.")
