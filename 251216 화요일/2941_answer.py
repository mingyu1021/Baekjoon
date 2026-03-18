# 1. 크로아티아 알파벳 리스트를 정의합니다.
croatia = ['c=', 'c-', 'dz=', 'd-', 'lj', 'nj', 's=', 'z=']

# 2. 단어를 입력받습니다.
word = input()

# 3. 리스트를 순회하면서 해당 알파벳이 단어에 있으면 '*'로 바꿉니다.
for i in croatia:
    word = word.replace(i, '*') 
    # replace 함수는 해당 문자가 여러 번 나와도 한 번에 다 바꿔줍니다.
    # 예: 'ddz=z=' -> dz=가 *로 바뀜 -> 'd*z=' -> z=가 *로 바뀜 -> 'd**'

# 4. 바뀐 문자열의 길이를 출력합니다.
print(len(word))