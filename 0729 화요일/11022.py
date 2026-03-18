T = int(input())

A = [None] * T
B = [None] * T
C = [None] * T

for i in range(0, T):
    A[i], B[i] = map(int, input().split())
    C[i] = A[i] + B[i]

for i in range(0, T):
    print(f'Case #{i+1}: {A[i]} + {B[i]} = {C[i]}')