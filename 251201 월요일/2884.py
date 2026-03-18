H, M = map(int, input().split())

M -= 45

if M < 0:
    H -= 1
    M = 60 + M

if M > 60:
    H += 1
    M -= 60

if H > 23:
    H -= 24
elif H < 0:
    H += 24

print(H, M)