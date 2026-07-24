import requests 
from pprint import pprint

url = "https://date.nager.at/api/v3/publicholidays/2025/KR"

# .text : json 데이터로 출력(자바기반)
# .json() : 딕셔너리(파이썬기반 )

response = requests.get(url).text
pprint(response, indent = 4)
# indent=4 : 들여쓰기 space 4

# 딕셔너리 : key에 정수, 문자열 올 수 있고, 작은 따옴표 가능
# [ ] : 리스트
# { } : 딕셔너리 

# json : key에 반드시 문자열, 큰 따옴표만 가능
# [ ] : 배열(array)
# { } : 객체(object) 

arr = list(map(int, input().split()))

# 초기화
max_v = float('-inf')  #- 음의 무한대

for index, element in arr :
    if element > max_v :
        # mav_v를 계속 더 큰 값이 나올 때마다 갱신
        max_v = element
        max_idx = index # 최대값 내올 때의 인덱스

print(max_idx)