num = int(input("Enter Number: "))
if num % 5 == 0 and num % 7 == 0:
    print("Divisible by Both")

age = int(input("Enter Age: "))
marks = int(input("Enter Marks: "))

if age >= 18 and marks >= 35:
    print("Eligible")
else:
    print("Not Eligible")
username = input("Enter User Name: ")
password = int(input("Enter Password: "))
if username =="admin" and password == 1234:
    print("Login Successful")
else:
    print("Invalid Login")