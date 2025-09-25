# Q 1.
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
def mul_numbers(a,b):
    return a*b
print(mul_numbers(a,b))

# Q 2.
num = int(input("Enter a number: "))
def is_even_or_odd(n):
    divided = n // 2
    product = divided * 2

    if product == n:
        print(f"{n} is even")
    else:
        print(f"{n} is odd")

# Q 3.
#  multiplication of numbers
a = int(input("Enter a:"))
b = int(input("Enter b:"))
def mul_numbers(a, b):
    return a * b
result = mul_numbers(a,b)
print(result)  # Output: 42

#Even or odd
number = int(input("Enter number:"))
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
print(check_even_odd(number))

# Factorial
n = int(input("Enter n value for factorial:"))
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
print(factorial(n))

#Largest of the given numbers
a1 = int(input("Enter a1:"))
b1 = int(input("Enter b1:"))
c1 = int(input("Enter c1:"))
def largest_of_numbers(a1, b1, c1):
    if a1 >= b1 and a1 >= c1:
        return a1
    elif b1 >= a1 and b1 >= c1:
        return b1
    else:
        return c1
print(largest_of_numbers(a1,b1,c1))

#reverse string(s)
str = input("enter string:")
def reverse_string(s):
    return s[::-1]
print(reverse_string(str))

#The function should return the number of vowels (a,e,i,o,u)
word = str(input("Enter the word : "))
def count_vowels(word):
    vowels ="aeiouAEIOU"
    count = 0
    for char in word:
        if char in vowels:
            count += 1
    return count
print(count_vowels(word))