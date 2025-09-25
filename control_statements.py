# Control statements in python

# 1. The IF Statement
score = 95
if score > 90:
    print("The IF Statement ")
    print("Excellent! You've earned an A.\n")

    #2. The IF-ELSE Statement
    num = 17
    if num % 2 == 0:
        print(f"{num} is an even number.")
    else:
        print(f"{num} is an odd number.")        

score = 78
if score > 90:
    grade = "A"
elif score > 80:   #EL-IF
    grade = "B"
elif score > 70:
    grade = "C"
elif score > 60:
    grade = "D"
else:
    print="FAIL"

    
print("The IF-ELIF-ELSE Statement")
print(f"A score of {score} gets agrade of {grade}.")
print(f"A score of "+str(score)+" gets a grade of "+grade+ ".\n")


# # 4. Nested IF-ELSE Statement
num = 85
if num > 78:
    if num >0:
        if num > 25:
            if num > 50:
                if num > 75:
                    print("The nested IF-ELSE Stements")
                    print(f"{num}is not greater than 75.\n")
else:
    print("The Nested IF-ELSE Statements")
    print(f"{num} is not greater than 75.\n")
    
