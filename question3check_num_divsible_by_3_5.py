num = int(input("Enter a number:"))
if num %5 == 0 and num %3 == 0:
    print(f"{num} is divisible by both 3 and 5")
elif num%3==0 or num%5==0:
    print(f"{num}is divisible by either 3 or 5 (but not both)")
else:
    print(f"{num} is not divisible by 3 or 5")