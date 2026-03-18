import sys

N = int(sys.stdin.readline())

# N = 1일 때 고려
if N == 1:
    N += 1

# 짝수는 소수X, N = 2도 소수
if N % 2 == 0 and N != 2:
    N += 1
        
while True:
    is_prime = True

    # 소수 판별 과정 ChatGPT 사용
    for i in range(3, int(N**0.5) + 1, 2):
       if N % i == 0:
           is_prime = False
           break
    
    if is_prime == False:
        N += 2
        continue

    palindrome_N = str(N)[::-1]
    if palindrome_N == str(N):
        break
    else:
        N += 2

print(N)
