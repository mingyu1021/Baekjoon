# 틀린 문제
T = int(input())

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

for _ in range(T):
    A, B = map(int, input().split())
    
    result_gcd = gcd(A,B)

    result = (A*B) // result_gcd
    print(result)
