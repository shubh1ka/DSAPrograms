nums =[4,5,6,7,22,1,3,44,55,9]
l=len(nums)
for i in range(0,l):
    for j in range(i+1,l):
        if nums[i]>nums[j]:
            temp=nums[i]
            nums[i]=nums[j]
            nums[j]=temp

print(nums)
