import sys
input = sys.stdin.readline

x, y, w, h = map(int, input().split())

# 각 축을 독립적으로 분리
# x축: 왼쪽 벽(x), 오른쪽 벽(w-x) 중 가까운 거리
# y축: 아래 벽(y), 위 벽(h-y) 중 가까운 거리
# 두 축 중 최솟값 → 직사각형 경계까지 최단거리
dist_x = min(x, w - x)
dist_y = min(y, h - y)

print(min(dist_x, dist_y))
# ```

# ---

# ### 비교 정리

# | 항목 | 기존 | Advanced |
# |------|------|----------|
# | 알고리즘 | 버블정렬 `O(n²)` | `min()` `O(n)` |
# | 코드 길이 | 8줄 | 1줄 |
# | 입력 속도 | `input()` | `sys.stdin.readline` |
# | 가독성 | 낮음 | 높음 |

# ---

# ### 핵심 인사이트
# ```
# (x, y) 기준 각 벽까지 거리:

# 왼쪽: x
# 오른쪽: w - x       →  min(x, w-x) = x축 최단거리
# 위: h - y
# 아래: y             →  min(y, h-y) = y축 최단거리

# 최종 답 = min(x축, y축)