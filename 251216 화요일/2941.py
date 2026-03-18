croatia_alphabet = ["c=", "c-", "d-", "lj", "nj", "s="]
croatia_cnt = [0] * 6
word = input()

for i in range(len(word)-1):
    for j in range(6):
        if word[i] == croatia_alphabet[j][0] and word[i+1] == croatia_alphabet[j][1]:
            croatia_cnt[j] += 1
            
length = len(word)
for i in range(6):
    length -= croatia_cnt[i]

if "z=" in word:
    if word[0] == "z" and word[1] == "=":
            length -= 1
    for i in range(len(word)-2):
        if word[i] == "d" and word[i+1] == "z" and word[i+2] == "=":
            length -= 2
        elif word[i] != "d" and word[i+1] == "z" and word[i+2] == "=":
            length -= 1

print(length)