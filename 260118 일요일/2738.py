import sys

N, M = map(int, sys.stdin.readline().split())
A = [[0] * M for _ in range(N)]
B = [[0] * M for _ in range(N)]
total = [[0] * M for _ in range(N)]

for i in range(N):
    A[i] = list(map(int, sys.stdin.readline().split()))

for i in range(N):
    B[i] = list(map(int, sys.stdin.readline().split()))

for i in range(N):
    for j in range(M):
        total[i][j] = A[i][j] + B[i][j]

for i in range(N):
    for j in range(M):
        print(total[i][j], end = " ")
    print()