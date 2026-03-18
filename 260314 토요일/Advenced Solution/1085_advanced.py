import sys
input = sys.stdin.readline

x, y, w, h = map(int, input().split())

# min() 한 줄로 처리 + 언패킹으로 가독성 향상
print(min(x, y, w - x, h - y))