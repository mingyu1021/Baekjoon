import sys
N = int(sys.stdin.readline())
cute = 0
notCute = 0

for i in range(N):
    answer = int(sys.stdin.readline())
    if answer == 1:
        cute += 1
    elif answer == 0:
        notCute += 1

if cute > notCute:
    print("Junhee is cute!")
else:
    print("Junhee is not cute!")
