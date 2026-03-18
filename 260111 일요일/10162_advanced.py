import sys

T = int(sys.stdin.readline())

if T % 10 != 0:
    print(-1)
else:
    # A버튼(300초): 몫은 횟수가 되고, 나머지는 T에 갱신됨
    a_cnt, T = divmod(T, 300)
    
    # B버튼(60초)
    b_cnt, T = divmod(T, 60)
    
    # C버튼(10초)
    c_cnt = T // 10 
    
    print(a_cnt, b_cnt, c_cnt)