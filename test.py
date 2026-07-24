item = ['hello', 'world', 'bye']

for i in range(3):   # 0, 1, 2
    print(items[i], end '')

# iterator 방식으로 순회한다.
# pythonic한 방식
for item in items :
    print(item, end = ' ')

# Q) 5번 반복하는 반복문을 만들어 주세요.
for _ in range(5):  #0, 1, 2, 3, 4
    pass 

# for문이 어려운 경우 ? -> 중첩이 많이될수록 어려워진다.
# 최대 4중 for문 까지는 쓰는 경우가 있다.(5중 for문 넘어가면 재귀로 ghkrdls )

for y in range(3): # 3행
    for x in range(4): # 4열
        print('#', end ='')
    print() # 줄바꿈

arr = ['apple','banana','melon','strawberry']

# Q) 몇 번째 index에 있는 element가 가장 단어의 길이가 길까?
# for element in arr :
    print element, end = ' ')

# 초기화(최대값이면 0)
length = 0
for index, element in enumerate(arr):
    # 최대값 코드 !!! 월말평가에 나올 확률 100%
    # length보다 큰 값이 나오면
    if len(element) > length :
        # length 갱신(더 큰 값으로)
        length = len(element)
        max_idx = index
    # 결국 남는 건 최대값

    print(f'{index+1}번째 {element}', end = ' ')

print(f'{max_idx+1}번째가 최대값')