def function_name():
    #code block
    print("Hello, world!")
function_name()


def greet():
    print("Welcome to python functions!")  
greet()

#Passing parameters
def greet_user(name="Sohit"):
    print("hello,",name)
greet_user()

#Funciton argument types
# a) Arguments are passed in order
def add(a,b):
    print("Sum is :",a+b)
add(5,10)

# Keyword arguments
# specify arguments by keyword name
def introduce(name,age):
    print(f"My name is {name} & I am {age} years old")
introduce("sohit",18)

#default argument
def greet(name="guest"):
    print("hello,",name)
greet()
