## varaibles 
# - instance variable  - defined under contructor
# - classlevel/ static level

## we use instance variables outside the class by creating its instance and s1.name, s1.job etc.
# when it comes to use instance varibales inside the class, we have methods whihc we define, 
# those are not dunder methods

## methods 
# - instance method - jaha jaha self keywor use kiya jata hai
# - class method
# - static method 

## what is init ?
# - inializes instance variable
# -  dunder method/ magic method
# - kab call hota hai ? - Jab class ka object banta hai
# - it has self keyword as a reserved argument

## we have another method to access instance variables inside the class
## we have to define it, its not a dunder method

# class student():
#     def __init__(self,sid,nm,job,mob,email,addr,dob):  # instance method qk we have used self
#         self.sid = sid # do not use ID as ID as a resevered lkeyword to get the address of any variable
#         self.name = nm 
#         self.job = job
#         self.mobile = mob
#         self.email = email 
#         self.address = addr
#         self.date_of_birth = dob
    
#     def get_name(self): # instance method qk we have used self
#         print(self.name)

# s1 = student(1,"Sanchita", "Sr. Software Engineer", "+91-9561626525", "s@gmail.com",
#              "Farnborough","23-07-1993" )

# print(s1)

# # s1.get_name() # call the method
        
# ## Adding more insatnce method

# class student():
#     def __init__(self,sid,nm,job,mob,email,addr,dob):  # instance method qk we have used self
#         self.sid = sid # do not use ID as ID as a resevered lkeyword to get the address of any variable
#         self.name = nm 
#         self.job = job
#         self.mobile = mob
#         self.email = email 
#         self.address = addr
#         self.date_of_birth = dob
    
#     def get_details(self):
#         print(f"""
# Student ID:- {self.sid}
# Student Name:- {self.name}
# Studnet Job:-{self.job}
# Student Email:-{self.job}
# Student DOB:-{self.date_of_birth}
# Student Address:-{self.address}""")
        
# s1 = student(1,"Sanchita","Sr. Software Engineer","s@gmail.com", "23-07-1993",
#              "Farnborough", "+91- 9561626525")

# s1.get_details()

# ## updating instance variable by method inside the class
# class student():
#     def __init__(self,sid,nm,job,mob,email,addr,dob):  # instance method qk we have used self
#         self.sid = sid # do not use ID as ID as a resevered lkeyword to get the address of any variable
#         self.name = nm 
#         self.job = job
#         self.mobile = mob
#         self.email = email 
#         self.address = addr
#         self.date_of_birth = dob
    
#     def __str__(self):
#         return f"{self.__dict__}"
    
#     def __repr__(self):
#         return str(self)
    
#     def set_name(self,nm): # update # setter/ mutator - jaha pe value set ya update krrhe ho
#         self.name = nm # method call ke time jo new value nm k liye pass hogi wo self.name m set ho jaygi
    
#     def get_details(self): # getter/accessor - jaha se value get/fecth /acees karrhe ho
#         print(f"""
# Student ID:- {self.sid}
# Student Name:- {self.name}
# Studnet Job:-{self.job}
# Student Email:-{self.job}
# Student DOB:-{self.date_of_birth}
# Student Address:-{self.address}""")
        
        
# s1 = student(1,"Sanchita","Sr. Software Engineer","s@gmail.com", "23-07-1993",
#              "Farnborough", "+91- 9561626525")
# s1.set_name("Arpit") #name update kiya maine. I can define this method as update_name as well
# s1.get_details() # i can define this method as fetch_details 

# s2 = student(2,"Divita","Sr. Software Engineer","d@gmail.com", "22-07-1993",
#              "Farnborough", "+91- 9522626525")
# s2.get_details()

## updating instance variable outside the class
# class student():
#     def __init__(self,sid,nm,job,mob,email,addr,dob):  # instance method qk we have used self
#         self.sid = sid # do not use ID as ID as a resevered lkeyword to get the address of any variable
#         self.name = nm 
#         self.job = job
#         self.mobile = mob
#         self.email = email 
#         self.address = addr
#         self.date_of_birth = dob
    
#     def __str__(self):
#         return f"{self.__dict__}"
    
#     def __repr__(self):
#         return str(self)
    
#     def get_details(self): # getter/accessor - jaha se value get/fecth /acees karrhe ho
#         print(f"""
# Student ID:- {self.sid}
# Student Name:- {self.name}
# Studnet Job:-{self.job}
# Student Email:-{self.job}
# Student DOB:-{self.date_of_birth}
# Student Address:-{self.address}""")
        
        
# s1 = student(1,"Sanchita","Sr. Software Engineer","s@gmail.com", "23-07-1993",
#              "Farnborough", "+91- 9561626525")
# s1.name= "Arpit"
# s1.Job = "AML Analyst" # will add new variable as "Job"
# s1.job = "BA4 Analyst" # will modify existing variable
# print(s1) 
# s1.get_details() # i can define this method as fetch_details 

# s2 = student(2,"Divita","Sr. Software Engineer","d@gmail.com", "22-07-1993",
#              "Farnborough", "+91- 9522626525")
# s2.get_details()


# ## let us delete some variable
# class student():
#     def __init__(self,sid,nm,job,mob,email,addr,dob):  # instance method qk we have used self
#         self.sid = sid # do not use ID as ID as a resevered lkeyword to get the address of any variable
#         self.name = nm 
#         self.job = job
#         self.mobile = mob
#         self.email = email 
#         self.address = addr
#         self.date_of_birth = dob

    
#     def set_name(self,nm): # update # setter/ mutator - jaha pe value set ya update krrhe ho
#         self.name = nm # method call ke time jo new value nm k liye pass hogi wo self.name m set ho jaygi
    
#     def delete_name(self):
#         del self.name 

#     def get_details(self): # getter/accessor - jaha se value get/fecth /acees karrhe ho
#         print(f"""
# Student ID:- {self.sid}
# Student Name:- {self.name}
# Studnet Job:-{self.job}
# Student Email:-{self.job}
# Student DOB:-{self.date_of_birth}
# Student Address:-{self.address}""")
        
        
# s1 = student(1,"Sanchita","Sr. Software Engineer","s@gmail.com", "23-07-1993",
#              "Farnborough", "+91- 9561626525")
# s1.set_name("Arpit") #name update kiya maine. I can define this method as update_name as well
# s1.get_details() # i can define this method as fetch_details 

# s2 = student(2,"Divita","Sr. Software Engineer","d@gmail.com", "22-07-1993",
#              "Farnborough", "+91- 9522626525")
# s2.get_details()

# s1.delete_name()
# #s1.get_details() - AttributeError: 'student' object has no attribute 'name' qk humne name delete kardiya
# # or get_details m self.name, nmae dhundhega
# print(s1.__dict__) # pehle wale se name delete hogya

# print(s2.__dict__) # dusre se nahi hua

# ## variable ko class ke bahar delete karte hai

# class student():
#     def __init__(self,sid,nm,job,mob,email,addr,dob):  # instance method qk we have used self
#         self.sid = sid # do not use ID as ID as a resevered lkeyword to get the address of any variable
#         self.name = nm 
#         self.job = job
#         self.mobile = mob
#         self.email = email 
#         self.address = addr
#         self.date_of_birth = dob
    
#     def set_name(self,nm): # update # setter/ mutator - jaha pe value set ya update krrhe ho
#         self.name = nm # method call ke time jo new value nm k liye pass hogi wo self.name m set ho jaygi

#     def get_details(self): # getter/accessor - jaha se value get/fecth /acees karrhe ho
#         print(f"""
# Student ID:- {self.sid}
# Student Name:- {self.name}
# Studnet Job:-{self.job}
# Student Email:-{self.job}
# Student DOB:-{self.date_of_birth}
# Student Address:-{self.address}""")
        
        
# s1 = student(1,"Sanchita","Sr. Software Engineer","s@gmail.com", "23-07-1993",
#              "Farnborough", "+91- 9561626525")
# s1.set_name("Arpit") #name update kiya maine. I can define this method as update_name as well

# del s1.name # class ke bahar self/refernece variable liknhe ki zrurt nahi hai self.name not req
# print(s1.__dict__) # i can define this method as fetch_details 

# s2 = student(2,"Divita","Sr. Software Engineer","d@gmail.com", "22-07-1993",
#              "Farnborough", "+91- 9522626525")
# print(s2.__dict__)

### instance method- is a method , which deals (declare/access/update/delete) with instance variables, 
# self is mandatory/reseved argumnent there

### calling instance method inside the class

class test():
    
    def test_m1(self):
        print("Inside m1")

    def test_m2(self):
        self.test_m1() # called m1 inside m2
        print("Inside m2")

t = test()
t.test_m2() # 
    
# self.test_m1() - test_m1() call hui
# print hua starment uska
# test_m2() ke pass aya wo print hu

## 
class test():
    
    def test_m1(self):
        print("Inside m1")

    def test_m2(self):
        print("Inside m2")
        self.test_m1() # called m1 inside m2
        

t = test()
t.test_m2() 

# test_m2() call hui
# wha ka stament print kiya qk test_m1 ko call statment k bad h
# test_m1() ke pass gaya or uska stament print kar diya

###
# student.delete_name() - you can't call any instance method using class name 
# jitne object banate ho s1, s2, s3 utni copies banti jati hai instance variable ki consturctor m
# s1, s2,s3 - 3 copy of self.name, self.side, self.dob etc.