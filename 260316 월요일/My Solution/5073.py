try:
    while True:
        a, b, c = map(int, input().split())

        if a == b == c == 0:
            break
        elif a == b == c:
            print("Equilateral")
            continue
        if a + b > c and b + c > a and a + c > b:
            if a == b or b == c or c == a:
                print("Isosceles")
            else:
                print("Scalene")
        else:
            print("Invalid")
        
except:
    pass
