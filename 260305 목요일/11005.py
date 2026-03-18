N, B = map(int, input().split())
chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
result = ""

k = 1
while B ** k <= N: # 부등호
    k += 1

# k = 5
while k > 0:
    k -= 1
    result += chars[N//B**(k)]
    N %= B**(k)

print(result)