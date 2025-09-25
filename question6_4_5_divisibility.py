num = int(input("Enter a number"))
if num %4 == 0 and num %5 == 0:
    print(f"{num} is divisible by both 4 and 5")
elif num%4==0 or num%5==0:
    print(f"{num}is divisible by either 4 or 5 (but not both)")
else:
    print(f"{num} is not divisible by 4 or 5")
