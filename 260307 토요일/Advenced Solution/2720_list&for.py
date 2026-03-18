T = int(input())

for _ in range(T):
    C = int(input())
    coins = [25, 10, 5, 1] # coins list
    counts = [] # coin counts

    for coin in coins:
        counts.append(C // coin)
        C %= coin # the rest
    
    print(*counts) # unpacking 리스트 요소를 공백을 두고 출력