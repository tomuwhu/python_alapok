def f(n, m):
    return "YES" if max(n, m) <= 2 * min(n, m) and (n + m) % 3 == 0 else "NO"

t = int(input())
for i in range(t):
    n, m = map(int, input().split())
    print(f(n, m))