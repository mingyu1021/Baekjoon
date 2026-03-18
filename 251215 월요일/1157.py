word = input()
alpha = ["Aa", "Bb", "Cc", "Dd", "Ee", "Ff", 
        "Gg", "Hh", "Ii", "Jj", "Kk", "Ll",
        "Mm", "Nn", "Oo","Pp", "Qq", "Rr",
        "Ss", "Tt", "Uu", "Vv", "Ww", "Xx",
        "Yy", "Zz"]
cnt = [0] * 26
max_cnt = 0

for i in word:
    for j in range(26):
        if i in alpha[j]:
            cnt[j] += 1

max_value = max(cnt)
max_index = cnt.index(max_value)

for i in range(26):
    if max_value == cnt[i]:
        max_cnt += 1

if max_cnt > 1:
    print("?")
else:
    print(alpha[max_index][0])