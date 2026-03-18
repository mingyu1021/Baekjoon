import sys

N = int(sys.stdin.readline())

for _ in range(N):
    ox = sys.stdin.readline()
    score = 0
    serial = 0

    for i in range(len(ox)):
        if ox[i] == "O":
            score += (1 + serial)
            serial += 1
        else:
            serial = 0

    print(score)
