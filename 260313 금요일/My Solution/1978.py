import math
N = int(input())
lst = list(map(int, input().split()))
count = 0

for i in lst:
    if i == 1:
        continue
    if i == 2:
        count += 1
        continue
    if i == 3:
        count += 1
        continue
    for j in range(2, int(math.sqrt(i)) + 1):
        if i % j == 0:
            break
        if j == int(math.sqrt(i)):
            count += 1

print(count)
