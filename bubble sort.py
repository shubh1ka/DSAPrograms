lst=[2,3,4,55,6]

l=len(lst)
temp=0

for i in range(0,l):
    for j in range(i+1,l):
        if lst[i]>lst[j]:
            temp=lst[j]
            lst[j]=lst[i]
            lst[i]=temp

print(lst)