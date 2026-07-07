str1 = input()
ln = len(str1)
str1=list(str1)
left = 0
right=ln-1
while(left<right):
    str1[left],str1[right]=str1[right],str1[left]
    left=left+1
    right=right-1

print("".join(str1))