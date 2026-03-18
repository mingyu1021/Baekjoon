x, y, w, h = map(int, input().split())

lst = [w-x, x, h-y, y]

#lst.sort()
for i in range(0, 4):
    for j in range(i, 4):
        if lst[i] > lst[j]:
            lst[i], lst[j] = lst[j], lst[i]




print(lst[0])