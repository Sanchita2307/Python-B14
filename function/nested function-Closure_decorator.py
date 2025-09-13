# ####### nested functions #####
# ####### 26-08-2025 ########

# ##.
# # def func1():
# #     print("Inside function 1")
# #     def func2():
# #         print("Inside function 2")
  
# # func2()
# # NameError: name 'func2' is not defined. Did you mean: 'func1'?

# ##.
# def func1(): #1
#     print("Inside function 1") # 3
#     def func2(): # 5
#         print("Inside function 2") # 6
#     func2() # 4
# func1() #2

# ## 
# print("Started") #1
# print("Before defining function1") #2
# def func1(): # 5
#     print("Inside function 1") # 6
#     def func2(): # 9
#         print("Inside function 2") # 10
#     print("Before function 2 call") # 7
#     func2() # 8
#     print("After function 2 call")

# print("Before function1 call") # 3
# func1() # 4
# print("After function 1 call") # 11
# print("Completed")

## Abhi tak humne func2 ko func1 ke ander hi define kiya or wahi call kiya hai or func1 ko bahar hi call kiya
## but now we want to call the func2 outside.
# ## So We want to or will return the function itself or this way usko memory referecne retrun krke 
## res m store karhe bahar call karenge

def func1():
    print("Inside function1")
    def func2():
        print("Inside function2")
    return func2 # function 2 ka memory location/ reference

res=func1() # res m func2 ka memory location store hua hai 
print(res)

# func1() ko call kiya to wo uper gaya print kiya Inside function1
# uske bad uska return statemtn hai return func2 (function 2 ka memory location)
# jisko humne res m store kiya
# or print kiya to function2 ka memory location o/p m aa gaya


# ab res k pass mein function 2 ka memory location hai 
# or we wan ki return function2 ka statemrnt ho, to humne usko function1 ke bahar call kiya
# return mein func2 ka memory location le liye
# usko res m store kar diya
# ab res ko call kar liya res()
# to wo jayega func2 k andar ko print karega waha ka statement

# def func1():
#     print("Inside function1")
#     def func2():
#         print("Inside function2")
#     return func2 # function 2 ka memory location/ reference

# res=func1()  # res m func2 ka memory location store hogya qk func1 ka return statemtn func2 hai
# res() # function2 ko call kiya 

# # or 
# def func1():
#     print("Inside function1")
#     def func2():
#         print("Inside function2")
#     return func2 # function 2 ka memory location/ reference

# res=func1()()  #func1() dega func2 ka meory location or () lagake aap func2 k memory location ko call krrhe ho

##
# def func1():
#     print("Inside function1")
#     def func2():
#         print("Inside function2")
#     return func2() # func2() ke call ke return m NONE ayega jo res m jake store hoga # now you're calling None()

# res=func1() # # res meing None store hoga
# res() # you're calling None()
# to error ayega -TypeError: 'NoneType' object is not callable

# # see below None print dekhke k liye
# def func1():
#     print("Inside function1")
#     def func2():
#         print("Inside function2")
#     return func2() # func2() ke call ke return m NONE ayega jo res m jake store hoga # now you're calling None()

# res=func1() # # res mein None store hoga
# print(res)

### this case is similar like
##  a=10
## a() - calling a whihc is an integer and integer can't be called same way None can;t be called

##
# def func1():
#     print("Inside functuon1")
#     def func2():
#         print("Inside function2")
#         return "abc" # func2() ka return statement
#     return func2() # func1() ka return statement

# res=func1() # abc store hua
# res()

# # TypeError: 'str' object is not callable
## do not call such things just print

# ##
def func1():
    print("Inside function1")
    def func2():
        print("Inside function2")
        return "abc" 
    return func2() #  yaha func2() csall ho rha hia

res=func1()
print(res)

## yaha fuction 2 call hi nahi hua to o/p sirf func1 ka print statemnt of abc
def func1():
    print("Inside function1")
    def func2():
        print("Inside function2")
    return "abc" 

res=func1()
print(res)

###### CLOSURE -------------------------------------------------------------------#######
## kisi bhi function ke andar agar aap kisi function ka addressor memory location return kar rahe ho
## that's called clousure


def func1():
    print("Inside function1")
    def func2():
        print("Inside function2")
    return func2 # function 2 ka memory location/ reference

res=func1() # res m func2 ka memory location store hua hai 
print(res)

## 
def outer_function(x):  # 2, x=5
    def inner_function(y): # 7, add_five(10), y=10 pass kiya hai
        return x + y   # inner function remembers x , #3, returning 5+y, #8, returning 5+10 =15 
    return inner_function #4 returning mem loc of inner_function(), # 9, rteurning 15

add_five = outer_function(5) # 1 outer_function(5) calling where x=5, #5, add_five mein mem inner_function ka mem loc
print(add_five(10))  # 15 # 6, inner function ko call krrna hai,  add_five() qk uska mem loc store hua hai isme
# primting 15

## sameprocess se printing 25
print(add_five(20))  # 25

##
def outer_function(x):
    def inner_function(y):
        return x+y
    return inner_function

add_five = outer_function(5)
print(add_five(10))
print(add_five(20))

##
def outer_fuction(x):
    def inner_function(y):
        return x//y
    return inner_function

divide_ten=outer_fuction(10)
print(divide_ten(2)) # calling func2 by divide_ten passing value of y =2

##
def divident(x):
    def divisor(y):
        return x/y
    return divisor

divide_twenty=divident(20)
print(divide_twenty(2))

## 
def multiplier(x):
    def multiply_by(y):
        return x*y
    return multiply_by

multiplier_ten=multiplier(10)
print(multiplier_ten(2))

##
def multiplier(x):
    def multiply_by(y):
        return x*y
    return multiply_by

multiplier_ten=multiplier(10)
print(multiplier_ten(2))

##
def multiplier(factor):
    def multiply_by(x):
        return x*factor
    return multiply_by

times3=multiplier(10)
print(times3(3))
times5=multiplier(10)
print(times5(5))

## 
def raise_to_power(power):
    def raise_to(x):
        return x**power
    return raise_to

res_raise=raise_to_power(5)
print(res_raise(10)) 

##
def counter():
    count = 0
    def increment():
        nonlocal count   # outer varible ko locally use kanre k loye
        count += 1
        return count
    return increment

counter_func = counter()

print(counter_func())  # 1
print(counter_func())  # 2
print(counter_func())  # 3

###### DECORATORS ----------------------------------------------------------------- ###################
## VARIABLES
 # lOCAL
 # GLOBAL
 # NONLOCAL

#Global variable
a=10
print(a)
def func():
    print(a)
func()

print(a)
list=[a,a,a]
print(list)

## 
def func():
    z = "zepto"
    print(z)
func()

## 
# def func():
#     z = "zepto" # local
#     print(z)
# func()
# print(Z) # NameError: name 'z' is not defined qk z function ka local variable h

##
z = "Zebra" # global
def func():
    z = "Zepto" # new local var
    print(z) 
func()
print(z)

## we want to chnage the global var inside teh func
z = "Zebra"
def func():
    global z # intimitaion to change the value of global var inside func
    z = "Zepto"
    print(z)
func()
print(z) # zepto not zebra because we have chnageg the val of global var inside the func

##
z = "Zebra"
def func():
    global z # intimitaion to change the value of global var inside func
    z = "Zepto"
    print(z) # "Zebra"
# func()
print(z) # "Zebra" qk funct call is commented

##
z = "Zebra"
def func():
    global z # intimitaion to change the value of global var inside func
    z = "Zepto"
    z = "ZZZZZ"
    print(z) # "ZZZZZ"
func()
print(z) # "ZZZZZ"