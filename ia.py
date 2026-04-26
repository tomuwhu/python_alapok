n = int(input())
l = [int(i) for i in input().split()]
a = 0
m = 0
for i in l:
    if i < m:
        a += m - i
    else:
        m = i
print(a)