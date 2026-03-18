import math
N = int(input())
# 한 변의 점 개수는 케이스마다 (기존 점 개수 - 1) 만큼 늘어남
# 0 -> 1         -> 2         -> 3         ...
# 2 -> 3 (2 + 1) -> 5 (3 + 2) -> 9 (5 + 4) ...
# N 회 

result = 2  # 한 변의 점 개수로 초기화
for i in range(N):
    result = result + (result - 1)

print(result ** 2)