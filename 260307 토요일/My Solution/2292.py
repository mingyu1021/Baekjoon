N = int(input())
C = ((N - 2) // 6)

sum = 0
k = 1

while True:
    if C == -1:
        print(1)
        break
    if C == 0:
        print(2)
        break

    if C <= sum:
        print(k+1)
        break

    else:
        k += 1
        sum += k