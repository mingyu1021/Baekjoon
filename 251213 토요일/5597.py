attendance = [0] * 30

for i in range(28):
    attend = int(input())
    attendance[attend-1] = 1

for a in range(30):
    if attendance[a] != 1:
        print(a + 1)

