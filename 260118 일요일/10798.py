import sys
str_lst = [[] for _ in range(15)]


for i in range(5):
    input_str = str(sys.stdin.readline())[:-1]
    for j in range(len(input_str)):
        str_lst[j].append(input_str[j])

for i in range(15):
    for j in range(len(str_lst[i])):
        print(str_lst[i][j], end = "")

