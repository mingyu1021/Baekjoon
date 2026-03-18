# 에라토스테네스의 체

M = int(input())
N = int(input())

min_value = -1
sum = 0

lst = [True] * 1001
lst[0] = False
lst[1] = False
 
for i in range(2, 32): # √1000 ≈ 31
    if lst[i]:
        for j in range(i*i, 1001, i):
            lst[j] = False

for i in range(M, N+1):
    if lst[i] == True:
        if min_value == -1:
            min_value = i
        sum += i


if min_value == -1:
    print(-1)
else:
    print(sum)
    print(min_value)