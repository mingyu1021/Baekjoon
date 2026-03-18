N, M = map(int, input().split())
basket = [0] * N

for _ in range(M):
    i, j, k = map(int, input().split())
    for a in range(i - 1, j):
        basket[a] = k

for i in range(0, N-1):
    print(basket[i], end = " ")
print(basket[N-1])