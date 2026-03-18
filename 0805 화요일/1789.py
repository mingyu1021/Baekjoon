S = int(input())
sum = 0
index = 0

while (sum + index) < S:
    index += 1
    sum += index

print(index)