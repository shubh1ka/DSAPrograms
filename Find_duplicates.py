lst=[2,3,2,3,5,2]

lst2=[]
count=0
for i in range(0,len(lst)):
    for j in range(i+1,len(lst)):
        if lst[i]==lst[j] and lst[i] not in lst2:
            lst2.append(lst[i])

print(lst2)
