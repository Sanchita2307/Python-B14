# 4 pillars of OOPS:
   # 1. Inheritance
   # 2. Polymorphism
   # 3. Abstraction
   # 5. Encapsulation

### INHERITANCE ####

### Object class ### by defualt parent of a class which has no parent 
# class student ():
#     pass

# class Teacher():
#     pass

# t= Teacher()
# print(t)

# o/p - Object class mein logic hai print(__str__) of child to agar kuch bhi print krne k liye nahi hai 
# wo memory location of child print krega
#  <__main__.Teacher object at 0x00000201DFB86BA0>

# class A:
#     def m1(self):
#         print("In A-m1")

# class B:
#     def m1(self):
#         print("In B-m1")

# b_obj = B()
# b_obj.m1()

# ## child pehle pne pass chekc karega hoga to parents k pass nahi jayega
# ## so o/p In B-m1
# class A:
#     def m1(self):
#         print("In A-m1")
    
# class B:
#     def m1(self):
#         print("In B-m1")

# b_obj = B()
# b_obj.m1()

# ## 
# # class A:
# #     def m1(self):
# #         print("In A-m1")
    
# # class B(): # == B(Object) , Object is the by default oarent of a class jiska koi parent nahi
# #     pass
# #     # def m1(self):
# #         # print("In B-m1")

# # b_obj = B()
# # b_obj.m1()

# ## since humne A and B ke beech mein relationship hi nahi establish kiya hai to wo m1 method dekhega B mein
# # waha nahi mila to wo object class k pass jaygega or object class k pass m1 method nahi hai to below error:
# #     b_obj.m1()
# #     ^^^^^^^^
# # AttributeError: 'B' object has no attribute 'm1'

# ## 
# class A:
#     def m1(self):
#         print("In A-m1")
    
# class B(A): 
#     pass
#     # def m1(self):
#         # print("In B-m1")

# b_obj = B()
# b_obj.m1()
# # print(dir(b_obj)) # m1 customized method

# # B mein check karega m1 method, nahi mila to A mein jayega. mil gya to print krega In A-m1

# ## 
# class A:
#     def m1(self):
#         print("In A-m1")
    
# class B(A): 
#     pass
#     # def m1(self):
#     #     print("In B-m1")

# class C(B):
#     def m1(self):
#         print("In C-m1")

# obj = C()
# obj.m1()

# #In C-m1

# ## 
# class A:
#     def m1(self):
#         print("In A-m1")
    
# class B(A): 
#     def m1(self):
#         print("In B-m1")

# class C(B):
#     pass
    # def m1(self):
    #     print("In C-m1")

# obj = C()
# obj.m1()
# In B-m1

## 
# class A:
#     def m1(self):
#         print("In A-m1")
    
# class B(A): 
#     pass
#     # def m1(self):
#     #     print("In B-m1")

# class C(B):
#     pass
    # def m1(self):
    #     print("In C-m1")
# obj = C()
# obj.m1()

# In A-m1

## 
# class A:
#     pass
#     # def m1(self):
#     #     print("In A-m1")
    
# class B(A): 
#     pass
#     # def m1(self):
#     #     print("In B-m1")

# class C(B):
#     pass
#     # def m1(self):
#     #     print("In C-m1")

# obj = C()
# obj.m1()
# # ab object class ke pass jayeg or attributeerror de dega

# ## 
# class A:
#     def m1(self):
#         print("In A-m1")
    
# class B(A): 
#     def m1(self):
#         print("In B-m1")

# class C():
#     pass
#     # def m1(self):
#     #     print("In C-m1")

# obj = C()
# obj.m1()

# attribute error qk C ka humne uper k kisi bhi class se relation establish nahi kiya hai

# class A:
#     def m1(self):
#         print("In A-m1")
    
# class B(A): 
#     def m1(self):
#         print("In B-m1")

# class C(B):
#     pass
#     # def m1(self):
#     #     print("In C-m1")

# obj = C()
# obj.m1()

# In A-m1

##
# class A:
#     def m1(self):
#         print("In A-m1")
    
# class B(A): 
#     def m2(self):
#         print("In B-m1")

# class C(B):
#     def m3(self):
#         print("In C-m1")

# obj = C()
# obj.m1() # m1() chld ke pass dkehega, nahi mila to uske parent B ke pass wha bhi nahi to uske poarent A ke pass
# obj.m3()
# obj.m2()

## now i don't want to call the methods of parnet class speartely/explicitly so we have super()
##### super() - is the keyword/method used to access the proerties of partent class


# class A:
#     def m1(self):
#         print("In A-m1")

# class B(A):
#     def m1(self):
#         super().m1() # calling m1 method of super/parent class
#         print("In B-m1")

# class C(B):
#     def m1(self):
#         super().m1() # calling m1 method of super/parent class
#         print("In C-m1")

# obj = C()
# obj.m1()
# jaise hi C ka obeject bana or m1 call hui, wo C ke pass dekhega m1 method
# now in m1 method of c, we're calling super class m1 method (calss B)
# B ki m1 method m jayaga, waha humne A ki m1 method ko call kiya hai
# print krega "In A-m1"
# jaha se jump karek aya hai waha wapas jayega, uske bad ka stament print krega class B mein - "In B-m1"
# yaha pe jaha se aya tha waha jayega o complete krega class C mein 0 "IN C-m1"

# ## 
class A:
    def m1(self):
        print("In A-m1")

class B(A):
    def m1(self):
        print("In B-m1")
        super().m1() # calling m1 method of super/parent class

class C(B):
    def m1(self):
        print("In C-m1")
        super().m1() # calling m1 method of super/parent class

obj = C()
obj.m1()

# # In C-m1
# # In B-m1
# # In A-m1

# ## 
# class A:
#     def m1(self):
#         print("In A-m1")
#         super().m1()

# class B(A):
#     def m1(self):
#         print("In B-m1")
#         super().m1() # calling m1 method of super/parent class

# class C(B):
#     def m1(self):
#         print("In C-m1")
#         super().m1() # calling m1 method of super/parent class

# obj = C()
# obj.m1()

## o/p - last mein eror isly ayeg aqk humne A class mien m1 method ko call kiya hai uske super class se
# A ki koi parent nahi h to uske parent Object class hogi
# since eObject class has no m1 method to wo error dega

# Drive/Desktop/Python_datascience/OOPS/Inheritance/Inheritance.py
# In C-m1
# In B-m1
# In A-m1
# Traceback (most recent call last):
#   File "c:\Users\l\OneDrive\Desktop\Python_datascience\OOPS\Inheritance\Inheritance.py", line 267, in <module>
#     obj.m1()
#     ~~~~~~^^
#   File "c:\Users\l\OneDrive\Desktop\Python_datascience\OOPS\Inheritance\Inheritance.py", line 264, in m1
#     super().m1() # calling m1 method of super/parent class
#     ~~~~~~~~~~^^
#   File "c:\Users\l\OneDrive\Desktop\Python_datascience\OOPS\Inheritance\Inheritance.py", line 259, in m1
#     super().m1() # calling m1 method of super/parent class
#     ~~~~~~~~~~^^
#   File "c:\Users\l\OneDrive\Desktop\Python_datascience\OOPS\Inheritance\Inheritance.py", line 254, in m1
#     super().m1()
#     ^^^^^^^^^^

##### MRO #### - jis direction mein aap flow chekc karreh ho is called 
## METHOD RESOLUTION ORDER
# C(B)- B(A) - A(Object)

print(C.__mro__)
#(<class '__main__.C'>, <class '__main__.B'>, <class '__main__.A'>, <class 'object'>)

print(B.__mro__)
# (<class '__main__.B'>, <class '__main__.A'>, <class 'object'>)

print(A.__mro__)
# (<class '__main__.A'>, <class 'object'>)

print(object.__mro__)  # object class ka koi parent nahi hai
# (<class 'object'>,)

