T = int(input())
result = []

for i in range(0, T):
    A = list(map(str, input().split()))

    value = float(A[0])
    for i in range(1, len(A)):
        if A[i] == '@':
            value *= 3
        if A[i] == '%':
            value += 5
        if A[i] == '#':
            value -= 7
    
    result.append(value)

for i in range(len(result)):
    print(f"{result[i]:0.2f}")
