a=int(input())
arr=[]

while a>0:
    arr.append(a%10)
    a//=10


arr.sort()



answer=0
for i in range(len(arr)):
    answer+=arr[i]*10**i

print(answer)
