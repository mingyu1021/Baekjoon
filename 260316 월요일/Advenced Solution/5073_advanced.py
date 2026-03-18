import sys

def solve():
    # 입력을 리스트로 한 번에 처리 (입력 속도 향상)
    for line in sys.stdin:
        # 정수 리스트로 변환 후 오름차순 정렬
        sides = sorted(map(int, line.split()))

        # 0 0 0 입력 시 종료
        if sum(sides) == 0:
            break

        a, b, c = sides     # 가장 긴 변이 c에 할당 (오름차순 정렬했기 때문)

        # 1. 가장 긴 변(c)이 나머지 두 변의 합보다 크거나 같으면 삼각형 불가
        if a + b <= c:
            print("Invalid")
        else:
            # 2. set을 이용해 중복 제거 후 남은 숫자의 개수 확인
            # set() -> 중복불허, 순서없음, 변경가능
            distinct_side = len(set(sides))

            if distinct_side == 1:
                print("Equilateral")
            elif distinct_side == 2:
                print("Isosceles")
            else:
                print("Scalene")

if __name__ == "__main__":
    solve()

            
