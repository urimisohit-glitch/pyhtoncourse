Weight = int(input("Enter your weight (in kg):"))
Height = float(input("Enter your height (in metres):"))
BMI = Weight/(Height**2)
print(f"Your BMI : ",BMI)
if BMI<18.5:
    print("You are underweight.")
elif 18.5<=BMI<24.9:
    print("Your weight is normal")
elif 24.9<=BMI<30:
    print("You are overweight")
else:
    print("You are obesed")
