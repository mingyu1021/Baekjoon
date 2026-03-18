# 내 풀이
T = int(input())
result = []

for _ in range(T):
    R, S = map(str, input().split())
    R = int(R)
    result.append((R, S))

for i in range(T):
    for j in result[i][1]:
        for _ in range(result[i][0]):
            print(j, end = "")
    print()


# 다른 사람
t=int(input())
for _ in range(t):
    n,s=input().split()
    for i in s:
        print(i*int(n),end="")
    print()

# 입력 -> 출력 -> 입력 -> 출력 으로 해도 정답 인정