lst = [None] * 9

for i in range(9):
    lst[i] = int(input())

max = lst[0]
max_index = 0

for i in range(9):
    if lst[i] > max:
        max = lst[i]
        max_index = i

print(max)
print(max_index + 1)

