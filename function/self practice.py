####-------------------------------------------------------------------------------------------------------------------###

##### SELF PRACTICE #####
# 1.
# Define a function divide(a, b) that returns the result of a / b.
# Call it as divide(10, 2) → what’s the output?
# Call it as divide(2, 10) → what’s the output?
# What happens if you call divide(5)?

# def divide(a,b):
#     return f"{a/b}"

# # res=divide(10,2)
# # print(res)

# # res=divide(2,10)
# # print(res)

# res=divide(5)
# print(res)

# 2.
# Write a function power(base, exp=2) that returns base ** exp.
# Call it as power(5)
# Call it as power(5, 3)


# def power(base,exp=2):
#     print(f"{base**exp}")

# # power(5)
#  power(5,3)

# 3.
# Create a function student_info(name, age, grade) and call it like:
# student_info("Alice", 20, "A")
# student_info(grade="B", name="Bob", age=19)
# 👉 Do both work? Why?
# What happens if you call student_info("Charlie", grade="A", age=21)?

# def studnet_info(name,age,grade):
#     print("Name:",name,"Age:", age, "Grade:", grade)

# studnet_info("Alice",20,"A") # positional argument
# studnet_info(grade="B",name="Bob",age=19) # keword argument
# studnet_info("Charlie", grade="A", age=21) # poistional and keyword arguments
# # studnet_info(grade="A", age=21,"Charlie") # error dega qk keyword arguments ko poistionla ke pehle ni lik sakte

## 4.
# Write a function multiply_all(*args) that multiplies all numbers.
# Call it as multiply_all(2, 3, 4) → ?
# Call it as multiply_all(5, 6) → ?
# If you pass no arguments (multiply_all()), what happens?

# def multiply_all(*args):
#     mul=1
#     for i in args:
#         mul*=i # mul=mul*i
#     return mul

# # res=multiply_all(2,3,4)
# # res=multiply_all(5,6)
# # res=multiply_all() # 1 o/p aygea qk mul = 1 and when you call empty tuple, means for loop will never run
# # but the value of mul will remain 1 so it will return mul and print 1
# print(res)


## 5.
# Write a function print_profile(**kwargs) that prints keys and values.
# Call it as print_profile(name="Eve", age=22, country="India")
# What happens if you call print_profile("Eve", 22)?

# def print_profile(**kwargs):
#     print(kwargs)

# # print_profile(name="Eve", age=22, country="India")
# # print_profile("Eve", 22) # erro dega qk kwargs doens;t accept positiola arguments 

# def tricky(a, b=5, *args, **kwargs):
#     return a + b + sum(args) + sum(kwargs.values())

# print(tricky(1, 2, 3, 4, x=5, y=10)) # defalt argument b=5 value changed to 2 while calling


# arr = [1,0,2,3,0,0,0,4,5,6,0,0,0,0,9,8,7] 
# print(len(arr)) # [1,2,0,3,0,0,0,4,5,6,0,0,0,0,9,8,7]
# for i in range(len(arr)-1): 
#     for j in range(len(arr)-1):
#         if arr[j] == 0:
#             arr[j+1], arr[j] = arr[j], arr[j+1] #arr[2], arr[1] = 
# print(arr)
        
