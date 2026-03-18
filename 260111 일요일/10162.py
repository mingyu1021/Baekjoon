import sys

T = int(sys.stdin.readline())
a_cnt = 0
b_cnt = 0
c_cnt = 0

while True:
    if T // 300 > 0:
        a_cnt += T//300
        T %= 300
        continue
    if T // 60 > 0:
        b_cnt += T//60
        T %= 60
        continue
    if T // 10 > 0:
        c_cnt += T//10
        T %= 10
        continue
    break

if T > 0:
    print(-1)
else:
    print(a_cnt, b_cnt, c_cnt)
        


