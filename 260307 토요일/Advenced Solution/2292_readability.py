N = int(input())

room = 1  # 벌집의 최댓값 (처음 시작은 1)
count = 1 # 지나가는 방의 최소 개수 (1번 방도 1개로 침)

# N이 현재 겹의 최댓값(room)보다 클 때만 반복
while N > room:
    room += 6 * count  # 최댓값은 6의 배수(6, 12, 18...)로 증가함
    count += 1         # 방을 하나 더 지나가야 하므로 카운트 증가

print(count)