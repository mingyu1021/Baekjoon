import math
M = int(input())
N = int(input())

min_value = -1
sum = 0

for i in range(M, N+1):
    is_prime = True
    for j in range(2, int(math.sqrt(i)) + 1):
        if i % j == 0:
            is_prime = False
            break
    
    if is_prime and i != 1 and i != 0:
        if min_value == -1:
            min_value = i
        sum += i

if min_value == -1:
    print(-1)
else:
    print(sum)
    print(min_value)