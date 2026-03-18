A, B, V = map(int, input().split())

count = 0

remaining = V - A

# 힌트 -> remaining을 A-B로 나누었을 때 나누어떨어지지 않으면 하루가 더 필요.
count = (remaining + (A-B) - 1) // (A-B)

print(count + 1)