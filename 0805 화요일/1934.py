T = int(input())

for _ in range(T):
    A, B = map(int, input().split())
    cd = 1
    
    
    if cd != 1:
        print(A*B//cd)
    else:
        print(A*B)
