S = input()
time = 0

for i in S:
    if i == "1":
        time += 2
        continue
    elif i == "A" or i == "B" or i == "C":
        time += 3
        continue
    elif i == "D" or i == "E" or i == "F":
        time += 4
        continue
    elif i == "G" or i == "H" or i == "I":
        time += 5
        continue
    elif i == "J" or i == "K" or i == "L":
        time += 6
        continue
    elif i == "M" or i == "N" or i == "O":
        time += 7
        continue
    elif i == "P" or i == "Q" or i == "R" or i == "S":
        time += 8
        continue
    elif i == "T" or i == "U" or i == "V":
        time += 9
        continue
    elif i == "W" or i == "X" or i == "Y" or i == "Z":
        time += 10
        continue

print(time)