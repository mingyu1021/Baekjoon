bowl = input()
total_cm = 10

for i in range(0, len(bowl)-1):
    if bowl[i] != bowl[i+1]:
        total_cm += 10
        continue
    total_cm += 5

print(total_cm)