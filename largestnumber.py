nums=[45,2,89,12,7]
largest=nums[0]
smallest=nums[0]
for i in range(1,len(nums)):
    if nums[i]>=largest:
        largest=nums[i]
    if nums[i]<=smallest:
        smallest=nums[i]
print("largest",largest)
print("smallest",smallest)

