A = int(input())
B = int(input())
C = int(input())
D = int(input())
E = int(input())

lst = [A, B, C, D, E]

for i in lst:
    if i < 40:
        index = lst.index(i)
        lst[index] = 40

sum = 0
for i in lst:
    sum += i

avg = sum // 5
print(avg)

