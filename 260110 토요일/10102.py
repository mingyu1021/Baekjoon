import sys
V = int(sys.stdin.readline())
vote_result = sys.stdin.readline()
A_cnt = 0
B_cnt = 0

for i in vote_result:
    if i == "A":
        A_cnt += 1
    elif i == "B":
        B_cnt += 1

if A_cnt > B_cnt:
    print('A')
elif A_cnt == B_cnt:
    print("Tie")
else:
    print("B")
