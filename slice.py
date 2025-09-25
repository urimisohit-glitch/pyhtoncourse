#slicing
fruits = ('apple','banana','mango','grapes','orange')
#slice from index 1 to 3 
print(fruits[1:3])
#slice from beginning upto index 3
print(fruits[:3])
#slice from index 2 to end
print(fruits[2:])

#reverse tuple
print(fruits[::-1])

#count method
numbers=(1,2,3,2,1,2)
count_2 = numbers.count(2)
print(count_2)

#index method    find index of the first occurance of an element
fruits=('apple','banana','mango','apple')
index_apple=fruits.index('apple')
print(index_apple)

#break pint
for number in range(1,10):
    if number == 5:
        print("Breaking the loop at number 5")
        print("Number :",number)

#find first even number
numbers=[1,2,3,4,5,6,7,8,9]
for num in numbers:
    if num %2 == 0:
        print("First even number found: ",num)
        break
    print(num)
else:
    print("no even number found")


while True:
    user_input = input("Enter 'exit' to stop: ")
    if user_input == 'exit' :
        print("Exiting loop....")
        break
    print("You entered :", user_input)

#continue statement
for number in range(1,6):
    if number == 3:
        print("Skipping number 3")
        continue
    print("number:", number)

#skip negative numbers
list1 = [-5,-10,-12,14,10,2,3,8,]
for num in list1:
    if num <0:
        continue
    print(num)

#skip multiple of 3
for i in range(1,10):
    if i%3==0:
        continue
    print(i)
