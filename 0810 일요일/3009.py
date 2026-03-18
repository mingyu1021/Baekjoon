a = [0, 0]; b = [0, 0]; c = [0, 0]
a[0], a[1] = map(int, input().split())
b[0], b[1] = map(int, input().split())
c[0], c[1] = map(int, input().split())

d = [0,0]
if a[0] == b[0]:
    d[0] = c[0]
elif a[0] == c[0]:
    d[0] = b[0]
elif b[0] == c[0]:
    d[0] = a[0]

if a[1] == b[1]:
    d[1] = c[1]
elif a[1] == c[1]:
    d[1] = b[1]
elif b[1] == c[1]:
    d[1] = a[1]

print(d[0], d[1])

# XOR 연산을 사용한 해결방안
x = 0
y = 0

for _ in range(3):
    px, py = map(int, input().split())
    x ^= px
    y ^= py

print(x, y)