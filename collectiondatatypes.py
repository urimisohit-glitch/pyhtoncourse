fruits = ['apple','banana','mango']
print(fruits)

#adding elements
fruits = ['apple','banana','mango']
fruits.append('orange')
print(fruits)

#removing elements
fruits = ['apple','banana','mango']
fruits.remove('banana')
print(fruits)
#changing an element
fruits = ['apple','banana','mango']
fruits[1]='grapes'
print(fruits)

#access elements from list
fruits = ['apple','banana','mango','grapes','orange']
print(fruits[0])  #first fruit
print(fruits[-1])   #last fruit

#sort the list
numbers = [5,2,7,9,1]
numbers.sort()
print(numbers)

#finding
list = ['apple','banana','watermelon','grapes','orange','pear']
a=input("Enter a fruit: ")
if a in list:
    print("a is in the list")
else:
    print("a is not in the list")

#tuple
colors=('black','blue','white','green','yellow')
print(colors[0])   #first color
print(colors[-1])  #last color

fruits=('apple','banana','mango','grapes','orange')
print(fruits[0])
print(fruits[-2])
print(fruits[-1])