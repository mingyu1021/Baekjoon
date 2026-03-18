N = int(input())
lst = list(map(int, input().split()))
sum = 0

max_score = lst[0]
for i in range(1,N):
    if lst[i] > max_score:
        max_score = lst[i]

for i in range(N):
    lst[i] = lst[i]/max_score*100
    sum += lst[i]

print(sum/N)

