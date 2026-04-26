n = int(input())
o = n * (n + 1) // 2
h1 = set()
h2 = set()
if o % 2 == 0:
    print("YES")
    target = o // 2
    current = 0
    for i in range(n, 0, -1):
        if current + i <= target:
            h1.add(i)
            current += i
        else:
            h2.add(i)
    print(len(h1))
    print(' '.join(map(str, h1)))
    print(len(h2))
    print(' '.join(map(str, h2)))
else:
    print("NO")