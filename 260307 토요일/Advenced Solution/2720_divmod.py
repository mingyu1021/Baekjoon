T = int(input()) # TEST Case

for _ in range(T):
    C = int(input()) # C cent

    # divmod() 몫과 나머지를 한 번에 계산해서 튜플로 반환.
    quarter, C = divmod(C, 25)
    dime, C = divmod(C, 10)
    nickel, penny = divmod(C, 5)
    
    print(quarter, dime, nickel, penny)
