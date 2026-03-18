N, M = map(int, input().split())
lst = []
for i in range(N):
    lst.append(i+1)

for _ in range(M):
    i, j = map(int, input().split())
    i -= 1
    j -= 1
    
    mid = (j-i+1)//2

    for a in range(0, mid):
        lst[i+a], lst[j-a] = lst[j-a], lst[i+a]


for i in range(N):
    print(lst[i], end=" ")