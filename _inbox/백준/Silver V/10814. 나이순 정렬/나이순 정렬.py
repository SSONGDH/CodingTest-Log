import sys
input = sys.stdin.readline

a = int(input())
arr = []

for _ in range(a):
    age, name = input().split()
    # 나이는 반드시 정수(int)로 변환해서 튜플로 저장
    arr.append((int(age), name))

# 첫 번째 요소인 나이(x[0])만 기준으로 정렬 (같은 나이는 입력순 자동 유지)
arr.sort(key=lambda x: x[0])

for age, name in arr:
    print(age, name)
