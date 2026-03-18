import sys

n = int(sys.stdin.readline())
a_total = 100
b_total = 100

for _ in range(n):
    a, b = map(int, sys.stdin.readline().split())
    if a == b:
        continue
    elif a > b:
        b_total -= a
    else:
        a_total -= b

print(a_total)
print(b_total)

