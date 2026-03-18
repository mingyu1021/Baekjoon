import sys
T = int(sys.stdin.readline())

for _ in range(T):
    N = int(sys.stdin.readline())
    most_school = ""
    most_alchol = 0

    for _ in range(N):
        S, L = map(str, sys.stdin.readline().split())

        if most_alchol < int(L):
            most_school = S
            most_alchol = int(L)
    
    print(most_school)
