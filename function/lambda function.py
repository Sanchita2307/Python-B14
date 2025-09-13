#### lambda fuction
# is anonymous function - has no name
# one liner function
# is used when a fucntion code isn't reusable at multiple places
# for complex queries, we don't use lambda function

##
def add(a,b):
    return a+b

print(add(5,5))

## using lambda function
lambda_add = lambda a,b:a+b
print(lambda_add(5,5))

## lambda using default argument
lambda_add = lambda a,b=10:a+b
print(lambda_add(20))

## lambda using if else (ternary operator) # jisko aap padh sakte ho 
is_even = lambda x : "Even" if x%2==0 else "Odd"
print(is_even(2))
# true false ke jagah pe even/odd or valid/invalid and likewise in case of turnary operator

## sort by first index of all the tuples
pairs=[(1,3),(5,1),(5,8),(6,0),(2,6)]
pairs.sort()
print(pairs)
# o/p - [(1, 3), (2, 6), (5, 1), (5, 8), (6, 0)] 
# yaha par sorting 0th index k basis pe horhi hai but we want any specific index so we will use lambda function
# to pehle (1,3) tuple aya qkuske 0th index pe 1 hai whihc is less tha 2 of (2,6) index and so on
# is method mein problem ayegi agar more than 2 values hai agar tuple m

pairs=[(1,3,5),(5,1),(5,8),(6,0),(2,6)]
pairs.sort()
print(pairs)

## so we will use sorted method and lambda function 
## sorted is inbuilt method
sorted_pairs=sorted(pairs, key=lambda x:x[1]) # yaha humne index 1 de diya hai sorting k liye
print(sorted_pairs)
# o/p - [(6, 0), (5, 1), (1, 3), (2, 6), (5, 8)]
# yaha par 1st index jiska choota hai wo sabse pehle aya 0 of tuple(6,0) then (5,1)


pairs=[(1,3,5),(5,1),(5,8),(6,0),(2,6)]
sorted_pairs = sorted(pairs, key= lambda x:x[1])
print(sorted_pairs)


pairs=[(1,3,5),(5,1,4),(5,8,6),(6,0,5,4),(2,6,3,1)]
sorted_pairs = sorted(pairs, key= lambda x:x[2])
print(sorted_pairs)

# if you give index 3 for sorting it will give out of index error for tuple becuase all the tuples 
# do not have the index 3. so mix index has tuple has to be taken


##### NESTED LAMBDA ---------------------------------------------------------------------------------------

def func1():
    def func2():
        print("Hi")
    return func2

res=func1()
print(res)

## outer lambda inner lambda ka reference retrun krega 
power = lambda x : (lambda y:y**x)
square = power(2) # power ko call kiya
print(square) # yeh sirf local lambda ka memory location dega

## 
power = lambda x : (lambda y:y**x)
square = power(2)
print(square(5))

# 1. power(2) call hua, x = 2
# 2. square = lambda y : y**2 , outer lambda ne inner lambda retrun kiya
# 3. square(5) matlab inner lambda ka memory location jo ki uper wale step k hisab se
# square mein store hua outer lambda nein return kiya to
# 4. ab print(square(5)) matlab y ki value 5 mil gyi inner lambda ko to lambda 5: 5**2 = 25

## conditional sorting
# list = ["A", "B", "D", "Q", "C"]
# list.sort()
# print(list)
# # above sroting is alphabaticall

# ## we want to srot on the basis of length
# list = ["Sanchita", "Arpit", "Atha", "Harshita"]
# sorted_list = sorted(list, key = lambda x:len(x))
# print(sorted_list)

#### Higher order functions with lambda -------------------------------------------------------
# filter
# reduce
# map

def func(x):
    if x%2==0:
        return True
    return False 

print(func(2))

# else likhne ki zarurat nahi hai agar true h condition to uper wala return lgea 
# or condition False hogyi to neeche wala return 

#### filter() -------------------------------------
mylist = [10,21,30,45,56,78,97]

# # def check_even(x):
# #     if x%2==0:
# #         print("hi")
# #         return True
# #     return False

# # res = filter(check_even, mylist)
# # print(res)

# # res= filter(lambda x : True if x%2==0 else False, mylist)
# # print(list(res))

# res = filter(lambda x: x%2==0,mylist)
# print(res)

#### map() ------------------------------------------------------------------------------------
# it needs a fuction, iterable
# mylist = [1,2,3,4,5,6,7,8,9,10]
map_func= map( lambda x: x**2, [1,2,3,4,5,6,7,8,9,10])
print(list(map_func))

# map_func = map(lambda x,y:x*y,[1,2,3],[4,5,6])
# print(list(map_func))

# map_func = map(lambda x,y:x*y,[1,2,3],[4,5,6],[1,2,3])
# print(list(map_func))

# why TypeError: 'list' object is not callable

#### reduce() -------------------------
# gives a single digit output. like list k sare elements ka sum
# isko import karni ki zarurt hoti hai

from functools import reduce

print(reduce(lambda x,y:x+y,[1,2,3,4,5,6]))


# for i in range(1,51):
#     if i %2 == 0:
#         print(f"even {i}")
#     else:
#         print(f"odd {i}" )

## why function is fiurst class object

# 1. function can be assigned to a variable
def greet():
    return "Hello"

res = greet()
print(res)

# it can return a function
def outer():
    def inner():
        return "I'm inner"
    return inner
res = outer()
print(res())

# it can be stored in a data structure
def add(a,b):
    res_add = a+b
    return res_add

def sub(a,b):
    res_sub = a-b
    return res_sub

mylist = [add,sub]
for f in mylist:
    print(f(20,10))

# it can be passed as an argument 
def square(x):
    return x*x

def cube(x):
    return x*x*x

def apply_function(func,value):
    return func(value)

print(apply_function(square,2))
print(apply_function(cube,3))

### lambda function filter, map, rduce
numbers = [1,2,3,4,5,6,7,8,9,10]
even_nums = filter(lambda x: x%2 ==0, numbers)
print(list(even_nums))

odd_nums = filter(lambda x : x%2!=0,numbers)
print(list(odd_nums))

#### map
square = map(lambda x: x**2,numbers)
print(list(square))


from functools import reduce
sum = reduce(lambda x,y : x+y,numbers)
print(sum)

mul = reduce(lambda x,y : x*y, numbers)
print(mul)

## 
list1 = [1,2,3,4]
list2 = [1,2,3,4]

mul_list = map(lambda x,y:x*y,list1 ,list2)
print(list(mul_list))