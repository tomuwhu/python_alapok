from functools import lru_cache
s = "géza kék az ég"
@lru_cache(None)
def f(i, j):
    if i >= j: return 0
    if s[i] == s[j]: return f(i + 1, j - 1)
    return min(f(i + 1, j), f(i, j - 1)) + 1

print(f(0, len(s) - 1))
