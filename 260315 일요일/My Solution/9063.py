import sys

N = int(sys.stdin.readline())

max_x = None
max_y = None
min_x = None
min_y = None

for _ in range(N):
    x, y = map(int, sys.stdin.readline().split())
    if max_x is None and max_y is None and min_x is None and min_y is None:
        max_x, max_y, min_x, min_y = x, y, x, y
    if max_x < x:
        max_x = x
    if min_x > x:
        min_x = x
    if max_y < y:
        max_y = y
    if min_y > y:
        min_y = y

area = (max_x-min_x) * (max_y-min_y)

print(area)