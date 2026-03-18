import sys

while True:
    n = int(sys.stdin.readline())
    factor = []

    if n == -1:
        break

    for i in range(1, n):
        if n % i == 0 and i not in factor:
            factor.append(i)

    if sum(factor) == n:
        print(n, "= ", end = "")
        print(*factor, sep=" + ")
    else:
        print(n, "is NOT perfect.")
        