from fractions import Fraction as F
from functools import lru_cache

# Stern's diatomic series (Calkin–Wilf tree)
@lru_cache(None)
def s(n):
    if n < 2:
        return n
    if not n % 2:
        return s(n // 2)
    return s((n - 1) // 2) + s((n + 1) // 2)


j = 0
for i in sorted([F(s(n), s(n + 1)) for n in range(1000)]):
    print(F(i), i - j)
    j = i
