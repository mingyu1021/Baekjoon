A, B = map(int, input().split()) # A시 B분
C = int(input()) # C분

if C // 60 > 0:
    A += C // 60
    B += C % 60
else:
    B += C

if B // 60 > 0:
    A += B // 60
    B = B % 60

if A // 24 > 0:
    A = A % 24

print(A, B)