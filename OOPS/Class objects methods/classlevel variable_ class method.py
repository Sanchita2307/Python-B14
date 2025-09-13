# Class level variable- common for all the instacnes 
# now lets say we have college name whihc will be same for all the students s1, s2, s3 and so on
# so we will declare college name on class level not in consturctor 
# qk even if we set it as defualt argument, wo bar bar dikhge on print but we don't want that
# bad mein we can see by printing it explicitly if we want
# or we can call it outside using class name
# sare instances k loye same copy rahegi alag alag nhi banegi like instance variable

## defining classlevel variable inside the class and accessing outside the class
class student():

    college_name = "Jabalpur Engineering College" # class level variable
    courses = ["EC", "IT", "CS", "Mechanical"] # class level variable

    def __init__(self,sid,nm,job,mob,email,addr,dob):  # instance method qk we have used self
        self.sid = sid # do not use ID as ID as a resevered lkeyword to get the address of any variable
        self.name = nm 
        self.job = job
        self.mobile = mob
        self.email = email 
        self.address = addr
        self.date_of_birth = dob

    
s1 = student(1,"Sanchita","Sr. Software Engineer","s@gmail.com", "23-07-1993",
             "Farnborough", "+91- 9561626525")
s2 = student(2,"Divita","Sr. Software Engineer","d@gmail.com", "22-07-1993",
             "Farnborough", "+91- 9522626525")

# print(s1.college_name)
# print(s2.college_name)
# or
print(student.college_name) # better jitne stiudnets h bar bar dekhne ki zarurt nahi as above
print(student.courses)
print(s1.__dict__)
print(s1.__dict__)

######---------------------------------------------------------------------------------------------------
## class method- is used for accessing class level variables
# @classmethod - is used as deocrtaor wen you define the method
# if you remove this decortaor it will remain normal instance method because you know you may use
# anything else in place of self bu self is recommended 
# cls is the first argumnet here
# accessing of cls method inside the class - cls.class_level_variable = cls.college_name
# cls is nothing but class = student in below example
#  you may access class_level vriable using student.college_name as well inside the class
# But better to use the reserved keyword - cls 

class student():

    college_name = "Jabalpur Engineering College" # class level variable
    courses = ["EC", "IT", "CS", "Mechanical"] # class level variable

    def __init__(self,sid,nm,job,mob,email,addr,dob):  # instance method qk we have used self
        self.sid = sid # do not use ID as ID as a resevered lkeyword to get the address of any variable
        self.name = nm 
        self.job = job
        self.mobile = mob
        self.email = email 
        self.address = addr
        self.date_of_birth = dob

    @classmethod
    def get_college_name(cls): # cls = class = student  
        print(cls)
        print(cls.college_name)

    
s1 = student(1,"Sanchita","Sr. Software Engineer","s@gmail.com", "23-07-1993",
             "Farnborough", "+91- 9561626525")
s2 = student(2,"Divita","Sr. Software Engineer","d@gmail.com", "22-07-1993",
             "Farnborough", "+91- 9522626525")

student.get_college_name()

## lets update using classlevel method 
class student():

    college_name = "Jabalpur Engineering College" # class level variable
    courses = ["EC", "IT", "CS", "Mechanical"] # class level variable

    def __init__(self,sid,nm,job,mob,email,addr,dob):  # instance method qk we have used self
        self.sid = sid # do not use ID as ID as a resevered lkeyword to get the address of any variable
        self.name = nm 
        self.job = job
        self.mobile = mob
        self.email = email 
        self.address = addr
        self.date_of_birth = dob

    @classmethod
    def get_college_name(cls): # cls = class = student  
        print(cls)
        print(cls.college_name)
     
    @classmethod
    def update_courses(cls):
        cls.courses = ["EC", "IT", "CS", "Mechanical", "IP","Civil"]
        # print(cls.courses) # we will print outside the class to see the before and after diff
 
    
s1 = student(1,"Sanchita","Sr. Software Engineer","s@gmail.com", "23-07-1993",
             "Farnborough", "+91- 9561626525")
s2 = student(2,"Divita","Sr. Software Engineer","d@gmail.com", "22-07-1993",
             "Farnborough", "+91- 9522626525")

print(student.courses)
student.update_courses()
print(student.courses)

## another way to add a new course/element to append in the list

class student():

    college_name = "Jabalpur Engineering College" # class level variable
    courses = ["EC", "IT", "CS", "Mechanical"] # class level variable

    def __init__(self,sid,nm,job,mob,email,addr,dob):  # instance method qk we have used self
        self.sid = sid # do not use ID as ID as a resevered lkeyword to get the address of any variable
        self.name = nm 
        self.job = job
        self.mobile = mob
        self.email = email 
        self.address = addr
        self.date_of_birth = dob

    @classmethod
    def get_college_name(cls): # cls = class = student  
        print(cls)
        print(cls.college_name)
     
    @classmethod
    def update_courses(cls,new_course):
        cls.courses.append(new_course)
        # print(cls.courses) # we will print outside the class to see the before and after diff
 
    
s1 = student(1,"Sanchita","Sr. Software Engineer","s@gmail.com", "23-07-1993",
             "Farnborough", "+91- 9561626525")
s2 = student(2,"Divita","Sr. Software Engineer","d@gmail.com", "22-07-1993",
             "Farnborough", "+91- 9522626525")

print(student.courses)
student.update_courses("Chemical")
print(student.courses)

## setting up new variables

class student():

    college_name = "Jabalpur Engineering College" # class level variable
    courses = ["EC", "IT", "CS", "Mechanical"] # class level variable

    def __init__(self,sid,nm,job,mob,email,addr,dob):  # instance method qk we have used self
        self.sid = sid # do not use ID as ID as a resevered lkeyword to get the address of any variable
        self.name = nm 
        self.job = job
        self.mobile = mob
        self.email = email 
        self.address = addr
        self.date_of_birth = dob

    @classmethod
    def get_college_name(cls): # cls = class = student  
        print(cls)
        print(cls.college_name)
     
    @classmethod
    def update_courses(cls,new_course):
        cls.courses.append(new_course)
        # print(cls.courses) # we will print outside the class to see the before and after diff
    
    @classmethod
    def set_new_deparment(cls,dept_list):
        cls.departments = dept_list
        print(f"Departments:- {cls.departments}")

s1 = student(1,"Sanchita","Sr. Software Engineer","s@gmail.com", "23-07-1993",
             "Farnborough", "+91- 9561626525")
s2 = student(2,"Divita","Sr. Software Engineer","d@gmail.com", "22-07-1993",
             "Farnborough", "+91- 9522626525")

student.set_new_deparment("Electronics,EC,IP,CS")

## you can use self to access class level variables but can' used cls or class (stuent) to
##  access instance varaibles
