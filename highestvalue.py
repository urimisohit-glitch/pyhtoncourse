#find the highest value
numbers = [10 ,12 ,16 ,19 ,44 ,55 ,23 ,45]
highest = numbers[0]
#loop through the list
for num in numbers:
    if num > highest:
        highest = num
print("The highest value is:", highest)