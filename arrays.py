# create integer array
import array
numbers= array.array('f',[1,2,3,4,5])
print(numbers)

#create float array
import array
float=array.array('f',[1.1,2.2,3.3])
print(float)

#OPERATIN ON ARRAY
#1. Accessing elements
nums=array.array('i',[10,20,30,40,50])
print(nums[0])
print(nums[2])

#2. Slicing arrays
import array 
nums=array.array('i',[10,20,30,40,50])
print(nums[1::4])
print(nums[::-1])

#3. Adding elements
import array
nums=array.array('i',[1,2,3])
nums.append(4)
print(nums)

#insert a specific index
nums.insert(1,10)
print(nums)

#4. Removing elements
nums.remove(10)
print(nums)

#remove elements by index
del nums[0]
print(nums)

#basic operators on array
print(len(numbers))
print(sum(numbers))
print(min(numbers))
print(max(numbers))

