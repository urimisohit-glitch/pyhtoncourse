#current bill
no_of_units = int(input("Enter No of units:"))
if no_of_units in range(1,101):
    print(f"Total current bill : {no_of_units * 5} rupees")
elif no_of_units in range(101,200):
    print(f"Total current bill : {no_of_units * 7} rupees")
else:
    print(f"Total current bill : {no_of_units * 10} rupees")