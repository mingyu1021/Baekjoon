import sys
input = sys.stdin.readline  # 입력 속도 최적화

def sieve_of_eratosthenes(limit):
    # 메모리 효율: bytearray 사용 (list[bool] 대비 8배 절약)
    is_prime = bytearray([1]) * (limit + 1)
    is_prime[0] = is_prime[1] = 0

    # 짝수 일괄 처리 (2 제외)
    is_prime[4::2] = bytearray(len(is_prime[4::2]))

    # 홀수만 체크 → 루프 횟수 절반으로 줄임
    i = 3
    while i * i <= limit:
        if is_prime[i]:
            is_prime[i*i::2*i] = bytearray(len(is_prime[i*i::2*i]))
        i += 2

    return is_prime

M, N = int(input()), int(input())

is_prime = sieve_of_eratosthenes(N)

# 슬라이싱으로 범위 한번에 처리
primes = [i for i in range(M, N + 1) if is_prime[i]]

if not primes:
    print(-1)
else:
    print(sum(primes))
    print(primes[0])  # 이미 오름차순 → 첫 번째가 최솟값