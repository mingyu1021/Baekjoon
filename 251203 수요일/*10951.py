# EOF 입력 처리
# 입력의 끝을 End of file으로 주어 프로그램을 끝내는 것
# try, except로 구현

while True:
    try:
        A, B = map(int, input().split())
        print(A + B)
    except:
        break