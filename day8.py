age = 20
if age >= 18 and age <= 60:
    print("Eligible")
num = 10
if num == 5 or num == 10:
    print("Matched")
num = 10
if not num == 5:
    print("Correct") 

num = int(input("Enter Number: "))

if num > 0 and num % 2 == 0:
    print("Positive Even Number")
else:
    print("Condition Not Matched")   

age = int(input("Enter Number: "))
permission = input("Permission (yes/no): ")

if age >= 18 or permission == "yes":
    print("Entry Allowed")

else:
    print("Entry Denied")

num = int(input("Enter Number: ")) 
if not num == 0:
    print("Number Is not Zero")
else:
    print("Number is Zero")     