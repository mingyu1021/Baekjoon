N = int(input())
max_total = 0

for i in range(N):
    total = 0
    a, b, c = map(int, input().split())
    if a == b == c:
        total += (10000 + a * 1000)
    elif a == b or a == c:
        total += (1000 + a * 100)
    elif b == c:
        total += (1000 + b * 100)
    else:
        total += (max(a, b, c) * 100)
    
    max_total = max(max_total, total)

print(max_total)
