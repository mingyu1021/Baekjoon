import math

N, K = map(int, input().split())

divisors = []
for i in range(1, int(math.sprt(N)) + 1):
    if N % i == 0:
        divisors.append(i)
        if i != N // i: # 중복 방지 (완전제곱수 예외처리)
            divisors.append(N // i)

divisors.sort()

print(divisors[K-1] if K <= len(divisors) else 0)