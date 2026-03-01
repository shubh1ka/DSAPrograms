arr = [2,6,8,9,22,22,33,101,3,1]
n = len(arr)
maxx = arr[0]
minn = arr[0]

for i in range(0,n):
    if arr[i]>maxx:
        maxx=arr[i]
    if arr[i]<minn:
        minn = arr[i]

print(maxx,minn)




