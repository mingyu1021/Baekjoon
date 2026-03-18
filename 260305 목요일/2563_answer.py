N = int(input()) # 색종이 개수
total_extent = 0
paper = [[0] * 100 for _ in range(100)]
for _ in range(N):
    a, b = map(int, input().split()) # (a, b) 입력
    for i in range(10):
        for j in range(10):
            paper[a + i][b + j] = 1

for i in range(100):
    for j in range(100):
        if paper[i][j] == 1:
            total_extent += 1

print(total_extent)
