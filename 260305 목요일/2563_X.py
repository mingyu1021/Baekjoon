N = int(input()) # 색종이 개수
total_extent = 300
dot = []

for _ in range(N):
    a, b = map(int, input().split()) # (a, b) 입력
    dot.append([a, b])

for i in range(N):
    for j in range(i + 1, N):
        x_diff = abs(dot[i][0] - dot[j][0])
        y_diff = abs(dot[i][1] - dot[j][1])
        if x_diff < 10 and y_diff < 10:
                total_extent -= (10-x_diff) * (10-y_diff)

print(total_extent)