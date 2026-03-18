N, M = map(int, input().split())
lst = []
for i in range(N):
    lst.append(i+1)

for _ in range(M):
    i, j = map(int, input().split())
    i -= 1
    j -= 1
    
    lst[i:j+1] = lst[i:j+1][::-1]


for i in range(N):
    print(lst[i], end=" ")