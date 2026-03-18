X = int(input())

lo, hi = 1, X

while lo < hi:
    mid = (lo + hi) // 2
    if mid * (mid + 1) // 2 >= X:
        hi = mid
    else:
        lo = mid + 1

count = lo

x = 1
y = 1

if count % 2 == 0:
    x = 1
    y = count
else:
    x = count
    y = 1

diff = count * (count + 1) // 2 - X

if count % 2 == 0:
    x = 1 + diff
    y = count - diff
else:
    x = count - diff
    y = 1 + diff

print(f"{y}/{x}")

