piece = [1, 1, 2, 2, 2, 8]
lst = list(map(int, input().split()))
need = []

for i in range(6):
    if piece[i] != lst[i]:
        need.append(piece[i]-lst[i])
    else:
        need.append(0)

for i in range(6):
    print(need[i], end=" ")