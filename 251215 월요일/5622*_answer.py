# 1. 다이얼에 적힌 알파벳 묶음을 리스트로 만듭니다.
# 인덱스 0: ABC (숫자 2) -> 3초
# 인덱스 1: DEF (숫자 3) -> 4초
dial = ['ABC', 'DEF', 'GHI', 'JKL', 'MNO', 'PQRS', 'TUV', 'WXYZ']

# 2. 단어를 입력받습니다.
word = input()

total_time = 0

# 3. 입력받은 단어의 각 알파벳을 하나씩 꺼내서 검사합니다.
for char in word:
    # dial 리스트를 순회하며 해당 알파벳이 어디에 있는지 찾습니다.
    for i in range(len(dial)):
        if char in dial[i]:  # 만약 알파벳이 dial[i] 문자열 안에 있다면
            total_time += (i + 3) # 걸리는 시간(인덱스 + 3)을 더합니다.
            break # 찾았으므로 더 이상 내부 반복문을 돌 필요가 없습니다.

print(total_time)