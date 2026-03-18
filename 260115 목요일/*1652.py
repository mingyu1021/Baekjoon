import sys
N = int(sys.stdin.readline())
lst = [[0]* N for _ in range(N)]
width_cnt = 0
length_cnt = 0

for i in range(N):
    OX = sys.stdin.readline()
    for j in range(N):
        if OX[j] == ".":
            lst[i][j] = 1

# 가로
for i in range(N):
    cnt = 0
    for j in range(N):
        if lst[i][j] == 1:
            cnt += 1
        else:
            if cnt >= 2:
                width_cnt += 1
            cnt = 0
        if j == N-1 and cnt >= 2:
            width_cnt += 1

# 세로
for i in range(N):
    cnt = 0
    for j in range(N):
        if lst[j][i] == 1:
            cnt += 1
        else:
            if cnt >= 2:
                length_cnt += 1
            cnt = 0
        if j == N-1 and cnt >= 2:
            length_cnt += 1

print(width_cnt, length_cnt)


# 작성하신 코드를 보니 열심히 고민하신 흔적이 보입니다! 다만, 아주 치명적인 실수 하나와 로직을 더 쉽게 만드는 팁이 있어서 그 부분만 콕 집어 힌트를 드릴게요.

# 1. 가장 중요한 힌트 (이건 꼭 고쳐야 해요!)
# lst를 만들 때 사용하신 코드에 문제가 있습니다.

# Python

# lst = [[0]* N] * N  # 이 부분이 문제입니다!
# 파이썬에서 이렇게 *를 사용해서 2차원 리스트를 만들면, 모든 행이 같은 메모리 주소를 공유하게 됩니다. 즉, **첫 번째 줄의 값을 바꿨는데, 모든 줄의 값이 똑같이 바뀌어버리는 마법(?)**이 일어납니다.

# 수정 제안: 리스트 컴프리헨션을 사용해서 진짜 개별적인 리스트를 만들어주세요.

# Python

# lst = [[0] * N for _ in range(N)]
# 2. 로직 힌트 (더 쉬운 방법)
# 지금 작성하신 방식은 i와 i+1을 비교하는 '두 칸 보기' 방식입니다.

# Python

# if lst[j][i] == 1 and lst[j][i+1] == 1:
# 이 방식도 가능은 하지만, counting 플래그를 껐다 켰다 하기가 꽤 까다롭습니다. (예를 들어 ... 3칸일 때와 ..... 5칸일 때 처리가 꼬일 수 있어요.)

# 조금 더 쉬운 생각의 전환: 두 칸을 묶어서 보지 말고, 한 칸씩 지나가면서 '연속된 빈칸의 개수'를 세어보세요.

# 빈칸(1)을 만나면? -> cnt를 1 증가시킨다.

# 짐(0)을 만나거나 줄이 끝나면? -> 지금까지 센 cnt를 확인한다.

# 확인할 때 cnt가 2 이상이면? -> width_cnt를 1 올리고, cnt는 다시 0으로 초기화.

# 이렇게 하면 "연속 2칸 이상"이라는 조건을 훨씬 직관적으로 처리할 수 있습니다.

# 3. 마지막 힌트
# 가로(width_cnt)를 다 구하신 뒤에는, 세로(length_cnt) 구하는 코드도 잊지 말고 추가해 주셔야 합니다! (가로 로직에서 i와 j의 위치만 바꾸면 됩니다.)