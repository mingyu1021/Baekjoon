import sys

max_value = 0
row = 0
col = 0
val = [[0] * 9 for _ in range(9)]

for i in range(9):
    val[i] = list(map(int, sys.stdin.readline().split()))

    for j in val[i]:
        if j >= max_value:
            max_value = j
            row = val[i].index(j) + 1
            col = i + 1

print(max_value)
print(col, row)