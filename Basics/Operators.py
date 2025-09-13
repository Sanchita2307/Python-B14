# OPERATORS
# 1. Arithmetic operators
# 2. Relational Operators or Comparison Operators
# 3. Logical operators 
# 4. Bitwise oeprators
# 5. Assignment operators
# 6. Special operators
## ternary operator - jisko aappadh sakte ho
## like- even or odd , valid or invalid based on if and else condition

# # 1. Arithmetic operators - + ,-, *, **, /(FLOAT DIVISON), //(INT DIVISION), %
# a=25
# a=a+10 # a+=10
# print(a)

# a=a*10 # a*=10
# print(a)

# a=a/10 # a/=10
# print(a)

# a=a//10 # a//=10
# print(a)

# a=a%10 # a%=10
# print(a)

# # 2. Relational Operators or Comparison Operators, >,<,==,<=,>=
# a=10
# b=10
# if(a>b):
#     print("a is greater")
# elif(a<b):
#     print("b is greater")
# elif(a==b):
#     print("both are equal")
# else:
#     print("Out of scope")

# ASCII VALUES COMPARISON
# print("a">"b") # 97>98, False
# print("a">"A") # 97>65, True
# print("A">"abcdefgh") #65>97, False- sirf first character ka comparison hoga qk pehle wale m sirf ek hi char h
# print("A"=="Abcdef") # A==A, False,true but then after A, null chars will be compared as many present on roght side
# print("ABC">"ABZ") #char to char comparison hota hai, 1st to 1st, 2nd to 2nd, 3rd to 3rd
# print("ABC"=="ABC") #  True
# # 3. Logical operators 
# # a=10,b=20,c=10
# # if(a==b and a==c):
# #     print("Hello")
# # elif(a==b and a)

# 3. Logical operators 
# and 
    # 0 0 =0
    #  0 1 =0
    #  1 0 =0
    #  1 1 =1

#one of the conditions fulfilled so won't print whatever is in the if block
a=10
b=20
name="Shivani"
if (a==b) and (name=="Shivani"):
    print("Valid")

#now both the consitions fulfilled
a=10
b=10
name="Shivani"
if (a==b) and (name=="Shivani"):
    print("Valid")

# pehla hi False mil gaya to execution wahi stop
if False and True and True and True:
    print("valid")

# or
    #  0 0 =0
    #  0 1 =1
    #  1 0 =1
    #  1 1 =1

# will print from if block as one of the conditions true
a=10
b=20
name="Shivani"
if (a==b) or (name=="Shivani"):
    print("Valid")

# below program will stop exection after name = "Shivani" qk or operator first true milne pe true ho jata hai
a=10
b=20
name="Shivani"
if (name=="Shivani") or (a==b):
    print("Valid")

# won't print anything qk 2no consitions false hogye, pehli check kiya fir wo dusre pe gya wo bhi false hogyi
a=10
b=20
name="Shivani"
if (name=="shivani") or (a==b):
    print("Valid") # min indenetaion of 4 as per PEP8 rule book under if else or any other statements 

# not
    # 0 =1
    # 1 =0
# print(not True)
# print(not False)
# print(not 1)
# print(not 0)
# print(not 2) # True, becuase everything (every char) has a bool value in python so 2 has

# bool value
# print(bool(True))
# print(bool(False))
# print(bool(0))
# print(bool(1))

# print(bool([])) # False, qk empty list has a length zero
# print(bool([    ])) # False, space isn't considered as chars
# print(bool([""])) # True, "" has some bool value

# print(bool({})) # False, empty set
# print(bool(())) # False, empty tuple

# # lets go back to NOT OPERATOR
# print(not [""]) # False, qk list with some char has True bool value
# print(not "abc")


# # 6. Special operators Identity Operator (is, is not) - checks for memory address basically 


# # print(hex(id(a))) # gives hexa address
# # id inbuilt function - a veriable consumes some memory from RAM so id function gives that location 

# a=10
# print(id(a)) #gives memory address of any object
# b=20
# print(id(b)) 
# c=30
# print(id(c))
# # above 3 has different memomery address as the values are diff but if 
# # and 10,20,30 have single referencing values a,b,c. 

# a=10
# b=10
# c=10
# print(id(a))
# print(id(b))
# print(id(c))
# # a,b,c will have same momoy location as value are same but all will be referencing to same memry location
# # sovalue 10 has 3 referenced variables refereincing to it , a, b &c

# a=10
# b=a
# c=b
# print(id(a))
# print(id(b))
# print(id(c))

# print(a is b) # True  - memory address of a and b are same so a is b is True 
# print(a is not b) # False - memory address of a and b are same so a is not b is not True

# # memory location in case of list will be different as list is mutable
# # and both are independent. Ek dusre mein hone wale changes se koi lena dena nahi hai

# a=[10,20,30]
# b=[10,20,30]

# # a[0]=100 #list b is not dependent of this change whether at the beginning both were same

# print(a)
# print(b)

# print(id(a))
# print(id(b))
# print(a is b) # False  - identity operator, compares memory address
# print(a == b) # True - comparison operator, compares content 
# print(a is not b) # True 


# # now memery locsation will be same
# # a=[10,20,30]
# # b=a
# # print(id(a))
# # print(id(b))
# # print(a is b) # True 
# # print(a is not b) # False

