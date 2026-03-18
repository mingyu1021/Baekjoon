import sys

N = int(input())
lst = list(map(int, sys.stdin.readline().split()))
min = lst[0]; max = lst[0]

for i in lst:
    if max < i:
        max = i
    if min > i:
        min = i
print(min, max)