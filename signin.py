#simple login system
username = "admin"
password = "abcd"

input_username = input("Enter username: ")
input_password = input("Enter password: ")
if (input_username ==  username) & (input_password == password):
        print("ACCESS GRANTED")
else:
        print("ACCESS DENIED")