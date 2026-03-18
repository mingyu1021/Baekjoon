N, B = map(str, input().split())
total_val = 0
chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

for i in range(len(N)):
    total_val += int(chars.index(N[len(N)-i-1])) * (int(B) ** i)

print(total_val)
