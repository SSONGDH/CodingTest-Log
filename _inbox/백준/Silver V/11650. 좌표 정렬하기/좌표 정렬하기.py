a=int(input())
arr=[]

for i in range(a):
    x,y=map(int, input().split())
    arr.append((x,y))

arr.sort()

for x,y in arr:
    print(x,y)
