##### 25/08/2025
###### FUNCTION WITH ARGUMENTS ######

# ARGUMNETS
# FORMAL ARGUMENTS

# ACTUAL ARGUMENTS
#  - positional 
#  - default
#  - keyword
#  - variable length
#  - variable length keyword

# ##. 
# def func(a):
#     print(a)

# func()
# TypeError: func() missing 1 required positional argument: 'a' -
# qk function calling ke time pe we didn't pass any value while creating we have passed one
# that's called argument. jitne creation k time p hai utne ki calling k time pe hona chahiye

# ## POSITONAL  - position k hisab se arguments value le lenge. yaha, a=10,b=20,c= 30 print hoga
# def func(a,b,c):
#     print(a,b,c)

# func(10,20,30)


# ## DEFAULT - c=20,defualt hai. a,b positional
# def func(a,b,c=20):
#     print(a,b,c)

# func(10,20)

# ## a is positional. b,c are default
# def func(a,b=20,c=30):
#     print(a,b,c)

# func(10)

# ## SyntaxError: parameter without a default follows parameter with a default
# # default argument always follows the positiona argument
# # def func(a,b=20,c):
# #     print(a,b,c)

# # func(10,30)

# ### KEYWORD ARGUMENT - order mein flixibility chahiye to calling k time pe vlaues assign kar denge
# # def func(a,b,c,d,e):
# #     print(a,c,b,d,e)

# # func(a=10,c=50,b=20,e=10,d=40)

# def func(a,b,c,d,e=80):
#     print(a,b,c,d,e)

# func(900, c= 30, d=40,b=20) # a is 900 poitional, e is defailt and b,c,d are keyword

# def func(a,b,c,d,e=80):
#     print(a,b,c,d,e)

# func(900,e=500, c= 30, d=40,b=20) # e override hogya

# ### VRAIABLE LENGTH ARGUMENT - *args , 
# min argumnet is 0, max is infinite
# args takes positional arguments while calling

# def func(a,b,c,d,e,f,g):
#     print(sum([a,b,c,d,e,f,g]))

# func(1,2,3,4,5,6,7)
# ## EVERYTIME ITS NOT POSSIBLE TO CHANGE THE NUMBE OF GIVEN ARGUMENTS a,b,c,d,e,f etc.
# ## so we give *args while defining and while calling, kitne bhi pass karo

# ##  *args method
# def func(*args):
#     print(args) # tuple k formm ayenge arguments
#     print(sum(args))

# func(1,2,3,4,5,6,7)

# ## 
# # ERROR DEGA QK a=10 ko accept karne k liye koi formal argument nahi hai or *args noral argument leta h 
# def func(*args):
#     print(args)
#     print(sum(args))

# func(a=10)

# ## 
# def func(a,*args):
#       print("Positinal- a:",a)
#       print("args:",args)
#       print(sum(args))

# func(10,20,30) # a will take 10 baki k sare args le lega

# ## 
# def func(a,b,*args):
#     print("Positinal- a and b:",a,b)
#     print("args:",args)
#     print(sum(args))

# func(10,20,30)

##
# def func(a,b,c,*args):
#     print("Positional- a and b and c:",a,b,c)
#     print("args:",args)
#     print(sum(args))

# func(10,20,30) # a,b,c = 10,20,30 and args 0 lega qk kuch or nahi hai available to wo empty tupleprint karega

# ## 
# def func(a,b,c,d,*args):
#     print("Positional- a and b and c:",a,b,c)
#     print("args:",args)
#     print(sum(args))

# func(10,20,30) # error, TypeError: func() missing 1 required positional argument: 'd'

# ## 
# def func(a,b,c,d,*args):
#     print("Positional- a and b and c:",a,b,c)
#     print("args:",args)
#     print(sum(args)) # TypeError: unsupported operand type(s) for +: 'int' and 'str'

# func(10,20,30,40,"abc") 
# print(sum) wali line seabnormal trmination of the code and uske bad ke sare lines ka execution kahatm

## comment out sum
# def func(a,b,c,d,*args):
#     print("Positional- a and b and c:",a,b,c)
#     print("args:",args)
#     # print(sum(args)) # TypeError: unsupported operand type(s) for +: 'int' and 'str'

# func(10,20,30,40,"abc") 
# ## o/p - Positional- a and b and c: 10 20 30
# args: ('abc',)

# def func(a,b,c,d=100,*args):
#     print("Positional/defualt",a,b,c,d)
#     print("args:",args)
#     print(sum(args)) 

# func(10,20,30,40,20)  # defualt argument 100 will be overridden by 40 here

# def func(a,b,c,d=100,*args):
#     print("Positional/defualt",a,b,c,d)
#     print("args:",args)
#     print(sum(args)) 

# func(10,20,30) # 10,20,30,100 , empty tuple for args and 0 for sum of args

###### VARIABLE LENGTH KEYWORD ARGUMENT ###### - **kwargs
# min argument 0 , max argument infinite
# *kwargs takes keyword arguments 

# ## datatype of *args- empty tuple
# def func(*args):
#     print(args)

# func()

# ## datatype of **kwargs -empty dictionary
# def func(**kwargs):
#     print(kwargs)

# func()

## TypeError: func() takes 0 positional arguments but 3 were given 
# becuase kwargs accepts only keyword argument 
# def func(**kwargs):
#     print(kwargs)

# func(10,20,30)

# ##
# def func(**kwargs):
#     print(kwargs)

# func(a=10,b=20,c=30,d=40)

# ## 
# def func(*args,**kwargs):
#     print("args:",args)
#     print("kwargs:",kwargs)

# func(40,50,a=10,b=20)

# ## 
# def func(a,b,*args,**kwargs):
#     print("Positional-",a,b)
#     print("args:",args)
#     print("kwargs:",kwargs)

# func(10,20,40,a=10,b=20,c=30,d=40)
## error-
#  func(10,20,40,a=10,b=20,c=30,d=40)
# TypeError: func() got multiple values for argument 'a'
# so we will rename the positional argument while defining

# ##
# def func(var1,var2,*args,**kwargs):
#     print("Positional-",var1,var2)
#     print("args:",args)
#     print("kwargs:",kwargs)

# func(10,20,40,a=10,b=20,c=30,d=40)

# ## 
# def func(var1,var2,*args,**kwargs):
#     print("Positional-",var1,var2)
#     print("args:",args)
#     print("kwargs:",kwargs)

# func(10,20,e=40,a=10,b=20,c=30,d=40)
# ## o/p
# # Positional- 10 20
# # args: ()
# # kwargs: {'e': 40, 'a': 10, 'b': 20, 'c': 30, 'd': 40}

# ##
# def func(var1,var2,*args,**kwargs):
#     print("Positional-",var1,var2)
#     print("args:",args)
#     print("kwargs:",kwargs)

# func(10,f=20,e=40,a=10,b=20,c=30,d=40)
# o/p - error qk var2 ke liye ek positional argument chahiye
#     func(10,f=20,e=40,a=10,b=20,c=30,d=40)
# TypeError: func() missing 1 required positional argument: 'var2'

######################33-----------------------------------------------
def multiplication(num):
    mul = 1
    for i in range(1,num+1):
        mul*=i
    return mul

print(multiplication(5))

def multiplication(*args):
    mul = 1
    for i in args:
        mul*=i
    return mul
print(multiplication(1,2,3,4,5))

def student_info(**kwargs):
    for k, v in kwargs.items():
        print(f"{k}----{v}")

student_info(name="Sanchita", age = 32)

