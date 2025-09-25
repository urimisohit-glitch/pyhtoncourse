import array
nums = array.array('i',[5,10,15,20,25,30])
print(nums[::2])

#
import array
nums = array.array('i',[5,10,15,20,25,30])
print(nums[:4])
n=0
for i in nums:
    if i==nums[4]:
        break
    else:
        n+=1
        print(n)


#
import array
nums = array.array('i',[1,2,3,4,5,6])
print(nums[::-1])