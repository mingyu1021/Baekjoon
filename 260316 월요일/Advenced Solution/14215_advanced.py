import sys

def solve():
    # 데이터를 한꺼번에 읽어 정렬
    nums = sorted(map(int, sys.stdin.readline().split()))
    a, b, c = nums

    # c의 최댓값은 (a + b - 1)과 원래 c 중 작은 값
    # 삼각형 조건: 가장 긴 변 < 나머지 두 변의 합
    max_c = min(c, a + b - 1)

    print(a + b + max_c)

if __name__ == "__main__":
    solve()
