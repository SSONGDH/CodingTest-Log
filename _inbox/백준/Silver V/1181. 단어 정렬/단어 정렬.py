from collections import deque

a=int(input())
arr=[]
check=[]
for _ in range(a):
    word=input()

    if  0==check.count(word):
        arr.append((len(word),word))

    check.append(word)

arr.sort()

for i,name in arr:
    print(name)
