# Identifier Rules
# 1. Should be meaningful and undestable like if i'm assigning a number to it, it should be num
# 2. Can't start with numbers/special character, like 1st = 1, 2nd= 2 etc. 
# 3. identifier mein 2 words ke beech mein -, +, = nahi use kar sakte, such as removed-element= [] syntax eror dega
# 4. Resereved keywrods shouldn't be used ("If,else, elif, for,while,list,tuple,set, and, or, not etc.")
# 5. It is case sensitive like if i have used count=0, it cannot be COUNT=0

#----------------------------------------------------------------------------------------------------------------------

# Properties of datatype
# 1. LIST
 # 1. Represented in square brackets
 # 2.Mutable -changable. Data inisde it can be changed/deleted/updated etc.
 # 3.Index based operation, slicing allowed 
 # 4.Ordered collection
 # 5.Allows duplciates
 # 6.Can contain homogenous and heterogenous data


# 2. TUPLE
 # 1.Represented in round brackets/paranthesis    
 # 2.Immuatable
 # 3.Index based operation
 # 4.Ordered collection
 # 5.Allows duplciates
 # 6.Can contain homogenous and heterogenous data 

# 3. Set
 # 1.Represented in curley bracket
 # 2. mutable
 # 3. no indexing, no slicing
 # 4. unordered collection of data (everytime you run it, you will get a different postion of data in o/p)
 # 5. Can contain homogenous and heterogenous data but it can't contain mutable datatypes in it
 #   like LIST in it.

# 4. DICTIONARY
 # 1. curly brackets with key-value pairs
 # 2. mutable
 # 3. ordered collection
 # 4. keys must be unique and immutable data types
 # 5. no indexing

#----------------------------------------------------------------------------------------------------------------
##### if

# # 1. checking airport name
# airport_code=input("Enter the airport code")
# if (airport_code=="LHR"):
#     print("The airport is Heathrow")
# if (airport_code=="MAN"):
#     print("The airport is Mancheseter ")
# if (airport_code=="LGW"):
#     print("The airport is Gatwick")
# if (airport_code=="STN"):
#     print("The airport is Stansted")

# # 2. checking country name
# country_code=input("Enter the country code")
# if country_code == "+91":
#     print("The country is India")
# if country_code == "+44":
#     print("The country is untied kingdom")
# if country_code == "+41":
#     print("The country is switzerland")

# 3. checking number is even or odd
# num=int(input("Enter the number"))
# if num % 2 == 0:
#     print("The number is even")
# if num % 2 != 0:
#     print("The number is odd")

# 4. checking destinations as per seasons
# month=input("Enter the month")
# summers=["March","April","May"]
# winters=["December","January","February"]
# rainy=["June","July","August","September"]
# autumn=["Octoer","November"]
# if month in summers:
#     print("Go Darjeeling")
# if month in winters:
#     print("Go Kashmir")
# if month in rainy:
#     print("Go Munnar")
# if month in autumn:
#     print("Go Jaisalmer")

# 5. advising on the basis of body temp
# temp=float(input("Enter the temperature"))
# if temp==98.6:
#     print("You don't have fever")
# if temp>98.6 and temp<101:
#     print("Take parcetamol for next 2 days")
# if temp>101 and temp<104:
#     print("Immediately consult a doctor")

#---------------------------------------------------------------------------------------------------------------
### if else
# 1. if, else and is operator
# list1 = [1,2,3,4,5]
# list2 = [1,2,3,4,5]
# if list1 is list1:
#     print(list1+list2)
# else:
#     print("Lists are not same")

# 2. advising city condition 
# city=["Mumbai","Jabalpur","Indore"]
# city=input("Enter the city")
# temp= int(input("Enter the temp"))
# if city == "Mumbai":
#     if temp>=0 and temp<30:
#         print("Its pleasant")
#     if temp>=30 and temp<40:
#         print("Its humid")
#     if temp>=40 and temp<50:
#         print("Heatwave")
#     if temp>50:
#         print("The temperature is out of range")
# else:
#     if city == "Indore" or city =="Jabalpur":
#         if temp>0 and temp<30:
#             print("Its pleasant")
#         if temp>=30 and temp<40:
#             print("Its hot")
#         if temp>=40 and temp<50:
#             print(f"Its {temp} degrees in {city}, don't go out")
#         if temp>=50:
#             print("The temparture is out of range")

# 3. advising vote eligibility
# age=int(input("Enter the age"))
# if age>=18:
#     print("You are eligible to vote")
# else:
#     print(f"You're {18-age} years younger to vote")

# # 4. advising wfo/wfh on the basis of entered day
# day=input("Enter day")
# if day=="Wednesday":
#     print("I will work from office")
# else:
#     print("I will work from home")

# 5.checking if the year is leap year
# year=int(input("Enter the year"))
# if (year%4==0 and year%100==0) or (year%400 == 0):
#     print("Leap year")
# else:
#     print("Not leap year")

#--------------------------------------------------------------------------------------------------------------
# #### if-elif-if
# # 1. calculator
# num1=int(input("Enter the num1"))
# num2=int(input("Enter the num2"))
# print("1.Addition","\nSubtraction","\nMultiplication","\nDivison")
# choice=int(input("Enter your choice"))
# if choice==1:
#     print("Perform addition")
#     add=num1+num2
#     print("Addition:",add)
# elif choice==2:
#     print("Perform subtraction")
#     sub=num1-num2
#     print("Subreaction:",sub)
# elif choice==3:
#     print("Perform multiplication")
#     mul=num1*num2
#     print("MUL:",mul)
# elif choice==4:
#     print("Perform divison")
#     div=num1/num2
#     print("Division",div)
# else:
#     print("Choice not available")

# # 2. perform either int divison of float divison
# num1=int(input("enter num1"))
# num2=int(input("enter num2"))
# choice=input("Enter you choice")
# if choice=="/":
#     print("Peform float divison")
#     divfloat=num1/num2
#     print("Float Divison is",divfloat)
# elif choice=="//":
#     print("Perform integer divison")
#     divint=num1//num2
#     print("Integer Divison is:",divint)
# else:
#     print("Operation not available")


# 3. BMI calcultion advice
# weight=int(input("Enter the weight in kgs"))
# height=float(input("Enter the height in meters"))
# BMI=weight/height*height
# if BMI>=18.5 and BMI<24.9:
#     print("You're healthy")
# elif BMI>=24.9 and BMI<29.9:
#     print("You're overweight")
# elif BMI>=29.9:
#     print("You're obese")
# else:
#     print("BMI out of range!")

# 4. rank on the basis of marks
# # marks=int(input("Enter the marks"))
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

# 5.  number is even ,odd, negative or 0
# num=int(input("Enter the number:"))
# if num>0:
#     print("Checking whether its even or odd")
#     if num%2==0:
#         print("The number is even")
#     else:
#         print("The number is odd")
# elif num<0:
#     print("Negative Number")
# else:
#     print("Zero")

#--------------------------------------------------------------------------------------------------------------
##### for loop

# # 1. for loop + dictionary, tea recipe
# tea_for_one = {"water":"1/4 cup","milk":"3/4 cup","tea":"1tsp","sugar":"1tsp","ginger":"1/4 tsp"}
# print("Ingredient","Quantity")
# print("----------","--------")
# for k,v in tea_for_one.items():
#     print(k,"-",v)

# # 2. for loop + list, adding items to my cart/list and printing it
# mycart=[]
# num=int(input("Enter the number of items to be added"))
# for i in range (1,num+1):
#     items=input("Add teh items to the cart")
#     mycart.append(items)
# print(mycart)

# # 3. alphabetes printing
# print("Printing small letters")
# print("---------------------")
# for i in range(97,123):
#     print(chr(i),end = " ")

# # 4. multiplication table
# num=int(input("Enter the number of which table needs to be printed"))
# for i in range(1,11):
#     tab=num*i
#     print(num,"*",i,"=",num*i)

# 5. counting vowels in a string
# count=0
# string=input("Enter your string ")
# for j in string:
#     if j in ["a","e","i","o","u","A","E","I","O","U"]:
#         count+=1
# print("The count of vowels is", count)

# # 6. for, continue, advising my fav fruits
# fruits=["Mango","Banana","Pear","Kiwi","Apple"]
# print("My favorite fruits")
# print("-------------------")
# for i in fruits:
#     if i == "Apple":
#         continue
#     print(i)

# # 7. for, continue, pass - python develper skills
# print("Skills requried to become a python developer")
# skills=["Java","C","Python","SQL","ML","Django","Flask","FastAPI"]
# for i in skills:
#     if i =="Python" or i == "Django" or i =="Flask":
#         pass
#     if i =="Java" or i == "C" or i =="ML":
#         continue
#     print(i)

# # 8. for, break - Budget watches
# print("Budget watches")
# print("---------------")
# watch_array={"Armani Exchange":25000,"Daniel Wellington":15000,"Michael Kors":35000,"Rado":250000}
# for k,v in watch_array.items():
#     if v>50000:
#         break
#     print(k,"-","INR",v)


# --------------------------------------------------------------------------------------------------------------
##### nested for loop
# 1. printing the cities in countries
countries={"India":["Delhi","Mumbai","Pune"],
           "UK":["London","Manschester","Belfast"],
           "Turkey":["Istanbul","Cappadocia","Pamakkule"]}

for country, cities in countries.items(): # k, ,v = country , cities
    print(country)
    for city in cities:
        print(" -",city)

# 2. Printing the cities in states
states={"MP":["Indore","Jabalpur","Satna"],
        "MH":["Pune","Mumbai","Satara"],
        "UP":["Ayodhya","Lucnow","Jhansi"],
        "HP":["Manali","Kasaul","Dalhousie"]}

for state,city in states.items():
    print(state)
    for cities in city:
        print(" -",cities)

# 3. printing employee name, empid and sal
employee={"Sanchita Jain":{431300:400000},
          "Arpit Jain":{431301:450000},
          "Atha Jain":{431302:250000}}

for name,profile in employee.items():
    print(name)
    for empid,sal in profile.items():
        print("-",empid,",",sal)


# 4. 
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
for i in range(1,6):
    for j in range(1,i+1):
        print(i,end=" ")
    print() # for new line

# 5.
# 1 2 3 4 5
# 1 2 3 4
# 1 2 3
# 1 2
# 1
for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

# --------------------------------------------------------------------------------------------------------------
#### while loop

#1. infinte loop
while True:
    print("yes")
    
#2. checking whether the number is palindrome or not
num=int(input("Enter the number"))
original_num=num
reversed_num=0
while num!=0:
    rem=num%10 #121%10=1, 12%10=2 ,1%2=1
    reversed_num= reversed_num*10+rem #1, 2, 1
    num=num//10 #num = 12, num=1, num=0 execution stopped
print(reversed_num)
if reversed_num==original_num:
    print("The number is palindrome")
else:
    print("The number isn't palindrome")

# 3.counting the number of digits in a number
# count=0
# num=int(input("Enter the number "))
# while num!=0:
#     rem=num%10
#     num=num//10
#     count+=1
# print("The number of digits are",count)

# # 4. entering atm pin 
atm_pin="34683"
attempts=0 #count
allowed_attempts=3

while attempts<allowed_attempts:
    pin=input("Enter the pin")
    if pin==atm_pin:
        print("Welcome to your account")
    else:
        attempts+=1
        print("Incorrect Pin",f"You have {allowed_attempts-attempts} left")
if attempts>=allowed_attempts:
    print("Your account is locked ")

# 5. when user enter exits, it comes out of the loop
while True:
    num1=int(input("Enter the num1"))
    num2=int(input("Enter the num2"))
    print("1.Addition","\n2.Subtraction","\n3.Multiplication","\n4.Divison","\n5.Exit")
    choice=int(input("Enter your choice"))
    if choice==1:
        print("Perform addition")
        add=num1+num2
        print("Addition:",add)
    elif choice==2:
        print("Perform subtraction")
        sub=num1-num2
        print("Subreaction:",sub)
    elif choice==3:
        print("Perform multiplication")
        mul=num1*num2
        print("MUL:",mul)
    elif choice==4:
        print("Perform divison")
        div=num1/num2
        print("Division",div)
    elif choice==5:
        print("Exit")
        break
else:
    print("Choice not available")
