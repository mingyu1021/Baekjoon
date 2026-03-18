# 에라토스테네스의 체
# 고대 그리스 수학자 에라토스테네스가 고안한 소수 탐색 알고리즘
# "체로 거르듯" 합성수를 걸러내고 소수만 남기는 방식

N = int(input())
lst = list(map(int, input().split()))

# 에라토스테네스의 체 Sieve of Eratosthenes
sieve = [True] * 1001 # 0~1000 전부 소수로 초기화
sieve[0] = sieve[1] = False

for i in range(2, 32): # √1000 ≈ 31
    if sieve[i]:
        for j in range(i*i, 1001, i):
            sieve[j] = False

print(sum(sieve[i] for i in lst))
