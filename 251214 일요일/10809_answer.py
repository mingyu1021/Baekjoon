S = input()

# 아스키 코드 소문자 범위: 'a'(97) ~ 'z'(122)
for i in range(97, 123):
    # chr(i)는 아스키 코드 숫자를 문자로 바꿔줍니다. (예: 97 -> 'a')
    # S에서 해당 문자를 찾아 위치를 출력합니다. 없으면 알아서 -1이 나옵니다.
    print(S.find(chr(i)), end=' ')



import string

S = input()

# string.ascii_lowercase는 'abcdef...z' 문자열을 가지고 있습니다.
for x in string.ascii_lowercase:
    print(S.find(x), end=' ')