#### User defined functions
# FUNCTION IS CALLED FIRST CLASS OBJECT

# use case exmaple:
# student data - I have 100 stduen data for which I've written some code and I may use it in multiple
# places/times so I will simply create a function and call it everytime I need
# calling is must. If you don't call, no o/p

# # Syntax
# def fucntion_name(args):
#     # statements 


## THIS WILL GIVE NO O/P QK CALL NAHI KIYA HAI
# def greet():
#     print("Hey")
#     print("Good morning")
#     print("How are you")

# # 1.
# def greet(): # defining the function
#     print("Hey")                 # statements
#     print("Good morning")
#     print("How are you")

# greet() # calling the function

# # 2.
# print("Before defining greet")
# def greet(): # defining the function
#     print("Hey")                 # statements
#     print("Good morning")
#     print("How are you")
#     print("---------------------")

# print("after defining greet")
# print("Memory location",id(greet))
# print("before calling greet")
# greet() # calling the function
# print("After calling greet")

# WHY FUNCTION IS CALLED FIRST CLASS OBJECT  ?
# 1. function can be taken as argument
# 2. function can retrun function
# 3. function can be assigned to variable

# # 3. 
# def square():
#     print("Sqaure of 5:",5**2)

# square()

# 5.  calling the function 5 times
# def square():
#     print("Sqaure of 5:",5**2)

# square()
# square()
# square()
# square()
# square()

## 6. for loop- above is not feasible. So kitne bhi bar call karna hai loop laga do
# def square():
#     print("The square of 5 is:",5**2)

# for i in range(1,6):
#     square()

## enumerate() - now I want to see how many times for the function being called 
# def square():
#     print("The square of 5 is:",5**2)

# for index, _ in enumerate(range(1,11), start=1):
#     print(index)
#     square()
#ENUMERATE ALWAYS STARTS FROM 0 SO YOU WILL HAVE TO GIVE A START TO IT OR ELSE THE FIRST VALUE INDEX WILL PRINT 0


##### return statement ####
### it can return any datatype, int, float, string, tuple,list,dictionary any datatype
### return stament ko print karana padega function k bahar calling k bad 

# # 4. 
# def square():
#     print("The square of 5 is:",5**2)

# res=square()
# print(res)

# QK YAHA HUM square() ko call krrhe hai or uska RESULT RES M STORE KRRHE HAI OR PRINT KARA RAHE HAI
# OR USKO PRINT KRRHE HAI TO WO CALL HOKE UPER JAYEGA USKO RETRUN M KUCH NAHI MILA TO RES M NONE STORE HOGA OR O/P 
# NONE DEGA. tO AGAR CALL K BAD PRINT KRRHE HO FUNCTION KI VALUE KO TO RETURN DENA PDEGA FUNCTION M.
# JO SCENARIO ISKE PEHLE KIYA HAI WAHA HUMNE SIRF FUNCTION KO CALL KIYA FUNCTON K CALL KO PRINT NAHI KARAYA/
# TO JAB CALL KIYA WO FUNCTION KE PASS GAYA WHA SE PRINT STAMENT EXCUTE KARDIYA .
## So we have to use return when you print the calling function as see below:
# def square():
#     print("The square of 5 is:",5**2)
#     return "Okay"

# res=square()  # o/p "Okay"
# print(res)

# def square():
#     return f"The square of 5 is {5**2}"
    
# res=square()
# print(res) # o/p willbe from retrun statement

## 7.  LIST WITH FUNCTION
# def square():
#     print("The square of 5 is:",5**2)

# mylist=[square(),square(),square()]

## 8. 
# def square():
#     print("The square of 5 is:",5**2)

# mylist=[square(),square(),square()]
# print(mylist) # o/p - [None, None, None] qk humne retrun nahi kiya kuch bhi or mylist ko print kra rahe hai
# while iske pehle wale program m humne list ko print nahi kraya sirf list k andra func call kiye hai
# to 3 calling k 3line m function bloack keprint wale o/p aa jaynge

### NOW WE WANT TO KEEP IT DYNAMIC NOT STATITC
# def square(num):
#     return f"The square of {num} is {num**2}"

# res=square(2)
# print(res)
# res=square(3)
# print(res)
# res=square() 
# print(res) # this will give error qk
# humne function defining k time pe value pas ki hai 
# or claling k time nahi-TypeError: square() missing 1 required positional argument: 'num'

# 9 . 1-50 k sare square
# def square(num):
#     return f"The squae of {num} is {num**2}"

# for i in range(1,51):
#     res=square(i)
#     print(res)

# # 10. now I want to get above into a list
# def sqaure(num):
#     return f"The square of {num} is {num**2}"

# mylist=[] # mylist=list()
# for i in range(1,51):
#     mylist.append(sqaure(i))
# print(mylist)

## or

# def sqaure(num):
#     return f"{num**2}"

# mylist=[] # mylist=list()
# for i in range(1,51):
#     mylist.append(sqaure(i))
# print(mylist)
# ## o/p is not user friendly so we'll go by dictionary

# # 11. Dictionary
# def square(num):
#     return f"{num**2}"

# mydict={}
# for i in range(1,51):
#     mydict[i]=square(i)
# print(mydict)

# #O/P :
# The cube is 8
# The cube is 27
# The cube is 64
# def cube(num):
#     return f"The cube of {num} is {num**3}"

# mylist=[cube(2),cube(3),cube(4)]
# print(mylist)

# # o/p [NA, NA, NA]
# def cube(num):
#     print("The cube is", num**3)

# mylist=[cube(2),cube(3),cube(4)]
# print(mylist)

##
# def cube_list(num):
#     return f"{num**2}"

# mylist = []
# for i in range(1,51):
#     mylist.append(cube_list(i))

# print(mylist)

##
# def cube_dict(num):  # function def # 1
#     return f"{num**3}" # 5 , returns 1 for i =1, 2 until 50

# mydict = {} # 2
# for i in range(1,51): # 3.
#     mydict[i]=cube_dict(i) # function calling # 4  

# print(mydict) # list printing # 6

# ## returning dictionary
# def cube_dict(num): #1
#     mydict = {} # 2
#     for i in range(1,num+1): # 3 
#         mydict[i]=i**3  # 4 , 3 and 4, 50 times until 50 uper niche honge 
#     return mydict 

# # print(cube_dict(50))
# #  or
# res = cube_dict(50)
# print(res)

# ### returning list
# def cube_list(num):
#     mylist = [] # mylist = list()
#     for i in range(1,num+1):
#         mylist.append(i**2)
#     return mylist

# res=cube_list(50)
# print(res)

# ## Now if you pass any string or float while calling the fucntion against res, you will get error
# # due to for i in range(1,num+1), num+1 mein string ya float ko add nahi kar paynge
# # so lets aply avalidation

# def cube_list(num):
#     if type(num) is not int:
#         return "Invalid number passed ! please pass a valid number!"
#     else:
#         mylist=list()
#         for i in range(1,num+1):
#             mylist.append(i)
#         return mylist
# res=cube_list("abcd")
# print(res)

# ## 
# def cube_list(num):
#     # if type(num)!=int:
#     if not isinstance(num,int):
#         return "Invalid number passed ! please pass a valid number!"
#     else:
#         mylist=list()
#         for i in range(1,num+1):
#             mylist.append(i)
#         return mylist
    
# res=cube_list(10.5)
# print(res)

# ### CAN WE HAVE MULTIPLE REUTURN STATEMENTS IN A FUNCTION -YES 
# ### NOT 1 AFTER ANOTHER BUT CONDITIONAL BASED AS SEE ABOVE. EK K NEECHE EK NAHI HO SAKTA
# ### AFTER RETURN, EXEUCTION STOPS

# ### CAN WE RETURN MULTIPLE VLAUES FROM A  FUNCTION ?
# def func():
#     return "a", "b", "c", [1,2,3], 123, {1:"a",2:"b"}, (1,2,3)

# res = func()
# print(res)

# ### ANY COMMA SEPERATED VALUE IS TUPLE SO O/P WILL BE A TUPLE

# ## 
# def func():
#     return "Hello"

# print(func)
# # res=func
# # print(res)

# ## ABOVE WILL PRINT MEMORY LOCATION OF THE FUNCTION QK NO PARANTHESIS AFTER func in print so we're not calling the function

# ## 
# def func():
#     return "Hello"

# print(func())
# ## ABOVE WILL PRINT HELLO

# ##
# def func():
#     pass

# print(func())
# ## ABOVE WILL PRINT NONE

# ## 
# def func():
#     return "Hello"

# res=func
# print(res)
# ## MEMORY LOCATION WILL BE PRINTED

# ##
# def func():
#     return "Hello"

# res=func # func ka memory location res ko assign kar diya
# print(res()) # or res ko res() karke call kar liya

# res1 = res
# print(res1()) # all same
# print(res())  # all same

### print(globals()) - TO CHEKC JITNE BHI MEMORY LOCATIONS OCCUPIUED HAI


# arr = [1,0,2,3,0,0,0,4,5,6,0,0,0,0,9,8,7] 
# print(len(arr)) # [1,2,0,3,0,0,0,4,5,6,0,0,0,0,9,8,7]
# for i in range(len(arr)-1): 
#     for j in range(len(arr)-1):
#         if arr[j] == 0:
#             arr[j+1], arr[j] = arr[j], arr[j+1] #arr[2], arr[1] = 
# print(arr)
        



