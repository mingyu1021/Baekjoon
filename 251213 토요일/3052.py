lst = [None] * 10
answer = []

for i in range(10):
    lst[i] = int(input())

for i in range(10):
    lst[i] %= 42

for i in range(10):
    if lst[i] not in answer:
        answer.append(lst[i])

print(len(answer))