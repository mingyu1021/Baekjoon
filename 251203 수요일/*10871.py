import sys
N, X = map(int, sys.stdin.readline().split())
lst = list(map(int, sys.stdin.readline().split()))
count = 0
answer = []

for i in range(N):
    if lst[i] < X:
        answer.append(lst[i])

for i in range(len(answer)-1):
    print(answer[i], end = " ")
print(answer[-1])