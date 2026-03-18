N, K = map(int, input().split())
lst = []

for i in range(1, N//2 + 1):
    if N % i == 0:
        lst.append(i)
lst.append(N)

if K <= len(lst):
    print(lst[K-1])
else:
    print(0)