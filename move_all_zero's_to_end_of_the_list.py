lst=[1,0,2,0,3,0,0,0,4,0]

pos=0
for i in range(0,len(lst)):
    if lst[i]!=0:
        lst[pos]=lst[i]
        pos+=1
    else:
        pass
for i in range(pos,len(lst)):
    lst[i]=0

print(lst)