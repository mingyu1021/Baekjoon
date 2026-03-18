import sys

N = int(sys.stdin.readline())
cnt = 0

for _ in range(N):
    word = sys.stdin.readline()
    lst = [word[0]]
    is_serial = True

    for i in range(1, len(word)):
        if word[i-1] != word[i] and word[i] in lst:
            is_serial = False
            break
        if word[i] not in lst:
            lst.append(word[i])
    
    if is_serial:
        cnt += 1

print(cnt)