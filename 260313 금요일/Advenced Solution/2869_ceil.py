import math
A, B, V = map(int, input().split())

# math 모듈 ceil 올림 함수 floor 내림 함수 round 반올림 int() 버림
print(math.ceil((V - A) / (A - B)) + 1)

# 한 줄 풀이
#print(-((A - V) // (A - B)))
