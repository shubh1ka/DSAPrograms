lst = [1,2,3,4,5,6,7]

ln=len(lst)
temp=0
for i in range(0,ln//2):
    j=ln-i-1
    temp=lst[j]
    lst[j]=lst[i]
    lst[i]=temp

print(lst)

