# Control Flow
   # condional Statement - if, elif, else
   # iterative Statement  - for, while loops 
   # transfer statement  - break, pass, continue 
 
# a=20
# if a==20:
#     print("twenty")
# elif a==30:
#     print("thirty")
# elif a==40:
#     print("fourty")
# else:
#     print("Invalid number")

# # taking input from user
# a=int(input("Enter a number:"))
# if a==20:
#     print("twenty")
# elif a==30:
#     print("thirty")
# elif a==40:
#     print("fourty")
# else:
#     print("Invalid number")

# # int("10") - possible
# # int("abc") - not possible

# # 1. check the temperature and give advice

# temperature=int(input("Enter the temperature: "))
# if temperature<0:
#     print("Freezing cold")
# elif temperature>=0 and temperature<25:
#     print("Cold")
# elif temperature==25:
#     print("Room temperature")
# elif temperature >25 and temperature < 40:
#     print("Hot")
# elif temperature > 40 and temperature<=50:
#     print("Heat Wave")
# else:
#     print("out of range")

# # 2. Grading system based on marks

# marks=int(input("Enter the marks"))
# if marks<35:
#     print("fail")
# elif marks>=35 and marks<60:
#     print("third divison")
# elif marks>=60 and marks<75:
#     print("second divison")
# elif marks>=75 and marks<90:
#     print("Distinction! First divison")
# elif marks>=90 and marks<=100:
#     print("Honours")
# else:
#     print("Marks out ot range!")


# marks = int(input("Enter your marks (0-100): "))

# if marks >= 90:
#     grade = "A+"
# elif marks >= 80:
#     grade = "A"
# elif marks >= 70:
#     grade = "B"
# elif marks >= 60:
#     grade = "C"
# elif marks >= 50:
#     grade = "D"
# else:
#     grade = "F"

# print(f"Your grade is: {grade}")
# # print("Your grade is: " + grade) # better way to achive above

# # The f before the string tells Python: “I want to insert variables directly inside this string.”
# # Anything inside {} will be replaced by the value of that variable.
# # So in our example, {grade} gets replaced with whatever grade the program calculated.

# # 3. Checking the day of the week
# day = input("Enter the day of the week: ").lower()

# if day == "monday":
#     print("Start of the work week!")
# elif day == "friday":
#     print("Almost weekend!")
# elif day == "saturday" or day == "sunday":
#     print("It's the weekend! Relax!")
# else:
#     print("Just a regular day.")

# 2. Simple traffic light program

# light= input("Enter the colour of light (red/yellow/green) ?")

# if light=="red":
#     print("Stop!")
# elif light=="yellow":
#     print("get ready to go!")
# elif light=="green":
#     print("good to go!")
# else:
#     print("Invalid color")

# # 3. Body Mass Index (BMI) checker


# # 4. Age group categorizer
# age=int(input("Enter the age:"))

# if age<18:
#     print("You're a teenager!")
# elif age>=18 and age<45:
#     print("You're an adult!")
# elif age>=45 and age<60:
#     print("you're entreing old age!")
# else:
#     print("You're an old age!")

# NESTED IF_ELIF
# 1. Checking Age and Category
# age=int(input("Enter the age:"))

# if age<18:
#     print("You're a minor")
# else:
#     if age<30:
#         print("You're a young adult")
#     elif age<60:
#         print("You're an adult")
#     elif age<120:
#         print("You're old age")
#     else:
#         print("Human can't be alive until",age,"years of age")
#         # print(f"Human can't be alive until {age} years of age") #another way to acive above


# 2. Write a program that asks the user for their age.
# If age < 13 → print "Child"
# If 13–19 → print "Teenager"
# If 20–59 → print "Adult"
# If 60+ → print "Senior Citizen"

# age=int(input("Enter the age"))

# if age<13:
#     print("Child")
# else:
#     if age>=13 and age<19:
#         print("Teenager")
#     elif age>=19 and age<59:
#         print("Adult")
#     elif age>=60:
#         print("Senior citizen")

# 3. Ask the user for a number.
# If it’s positive → check whether it’s even or odd.
# If it’s negative → print "Negative number".
# If it’s zero → print "Zero".

num=int(input("Enter the number:"))
if num>0:
    print("Checking whether its even or odd")
    if num%2==0:
        print("The number is even")
    else:
        print("The number is odd")
elif num<0:
    print("Negative Number")
else:
    print("Zero")

# 4. Student Grade System
# Take marks from the user (0–100).
# If marks ≥ 90 → Grade A
# If marks ≥ 75 → Grade B
# If marks ≥ 50 → Grade C
# Else → Fail
# Inside each grade check:
# If marks are exactly 100, print "Perfect Score!"

# marks = int(input("Enter the marks (0-100):"))
# if marks>=90:
#     print("Grade A")
#     if marks==100:
#         print("Perfect Score!")
# elif marks>=75:
#     print("Grade B")
#     if marks==100:
#         print("Perfect Score!")
# elif marks>=50:
#     print("Grade C")
#     if marks==100:
#         print("Perfect Score!")
# else:
#         print("fail")

# # 5. ATM Withdrawal Check
# # Ask the user for balance and withdrawal amount.
# # If withdrawal amount ≤ balance
# # If amount is a multiple of 100 → print "Transaction Successful"
# # Else → print "Enter amount in multiples of 100"
# # Else → print "Insufficient Balance"

# balance=int(input("Enter the balance"))
# withdrawal=int(input("Enter the withdrawal amount"))

# if withdrawal<=balance:
#     if withdrawal%100==0:
#         print("Transaction Successful")
#     else:
#         print("Enter amount in multiples of 100")
# else:
#     print("Insufficient Balance")

# 5. Weather Suggestion
# Ask the user for city (Delhi, Mumbai, Chennai) and temperature.
# If city = Delhi
# If temp ≥ 40 → print "It’s too hot in Delhi"
# Else → print "Weather is moderate in Delhi"
# If city = Mumbai
# If temp ≥ 30 → print "It’s humid in Mumbai"
# Else → print "Pleasant weather in Mumbai"
# If city = Chennai → Always print "Chennai is warm!"
# Otherwise → print "City not recognized"

city=input("Enter the city Delhi/Mumbai/Chennai")
temp = int(input("Enter the temperature "))

if city=="Delhi":
    if temp>=40:
        print(f"Its too hot in{city}")
    else:
        print("Whether is moderate in Delhi")
elif city=="Mumbai":
    if temp>=30:
        print("Its humid in Mumbai")
    else:
        print("Its pleasant in Mumbai")
elif city=="Chennai":
    print("Chennai is Warm")
else:
    print("City not recognized!")

# 7. Login System
# Take username and password input.
# If username is correct
# If password is correct → print "Login Successful"
# Else → print "Wrong Password"
# Else → print "Invalid Username"

original_uname="Sanchita"
original_password="12345678"

username= input("Enter username")
password= input("Enter password")

if username==original_uname:
    if password==original_password:
        print("Login Successful")
    else:
        print("Wrong Password")
else:
    print("Invalid Username")
