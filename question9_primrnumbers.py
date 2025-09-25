num=int(input("Eneter a number: "))
if num%2!=0 and num%5!=0 and num%7!=0 and num%3!=0 and num%11!=0 and num%13!=0 and num%17!=0 and num%19!=0 and num%23!=0 and num%29!=0:
    print(f"{num} is a prime number")
else:
    print(f"{num} is a composite number")




#new method
num = int(input("Enter a number: "))
count=0
for i in range(1,num+1):
    if (num%i==0): #13%1==0, 13%2==0, ......13%13==0
        count+=1  #count=1, count=2


if (count==2):
    print("the given number is prime number")
else:
    print("the given number is not a prime number")