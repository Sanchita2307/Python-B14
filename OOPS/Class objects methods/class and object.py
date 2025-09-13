# # class Student():
# #     def __init__(self):
# #         self.name="Sanchita" # consturct 
# #         self.age=32 # consturcting the variables /initialising the variables

# # s1 = Student()
# # print(s1.name)  # gives the names
# # print(s1.__dict__) # we can see the o/p in dictionary form

# # s2 = Student()
# # print(s2.__dict__)

# # s3 = Student()
# # print(s3.__dict__)

# # ##
# # # s2 = Student
# # # print(s2.__name__) # this will return the class name - Student 

# # # above program has static value. name = "Sanchita" , age = 32

# # # lets change the age after creating obe
# # s4 =  Student()
# # s4.age = 30
# # print(s4.__dict__) # value will change here

# ## we don't  want static values for everyone
# # class Student():
# #     def __init__(self,nm,ag):
# #         self.name=nm
# #         self.age=ag

# # s1 = Student("Sanchita",32) # yaha mandatroy positional arguments pass karne padenge jo __init__ m define kiye hai
# # print(s1.__dict__)

# ## 
# # class Student():
# #     def __init__(self,nm,ag,hght,cty):
# #         self.name = nm
# #         self.age = ag
# #         self.height = hght
# #         self.city = cty

# # s = Student("Sanchita",32,"5.2","Farnborough")
# # print(s.__dict__)

# # when you print, you have to use left side of the arguments like self.name etc.
# # right ones are only locals to define the arguments those were passed while creating the method

# ## creating mutiple obj
# # class Student():
# #     def __init__(self,nm,ag,hght,cty):
# #         self.name = nm
# #         self.age = ag
# #         self.height = hght
# #         self.city = cty

# # s1 = Student("Sanchita",32,"5.2","Farnborough")
# # print(s1.__dict__)
# # s2 = Student("Arpit",34,"5.11","Farnborough")
# # print(s2.__dict__)
# # s3 = Student("Divita",2.5,"3","Farnborough")
# # print(s3.__dict__)


# # ## passing objects to the list, why creating ,multiple obj 
# # class Student():
# #     def __init__(self,nm,ag,hght,cty):
# #         self.name = nm
# #         self.age = ag
# #         self.height = hght
# #         self.city = cty

# # student_list = [Student("Sanchita",32,"5.2","Farnborough"),
# #                 Student("Arpit",34,"5.11","Farnborough"),
# #                 Student("Divita",2.5,"3","Farnborough")]

# # for s in student_list:
# #     print(s.__dict__)

# # ## now you know sabka location Farnborough hai to method mein city ko defalut argument pass kar do
# # class Student():
# #     def __init__(self,nm,ag,hght,cty="Franborough"):
# #         self.name = nm
# #         self.age = ag
# #         self.height = hght
# #         self.city = cty
    
# # student_list = [Student("Sanchita", 32, "5.2"),
# #                 Student("Arpit", 34 , "5.11"),
# #                 Student("Divita", 2.5, "3")]

# # for s in student_list:
# #     print(s.__dict__)

# ##  now we have a studnet who doesn't live in default city
# # so we will pass explicity while obj creation and the o/p city will be overridden
# # class Student():
# #     def __init__(self,nm,ag,hght,cty="Farnborough"):
# #         self.name = nm
# #         self.age = ag
# #         self.height = hght
# #         self.city = cty

# # s1 = Student("Sanchita",32,"5.2")
# # print(s1.__dict__)
# # s2 = Student("Arpit",34,"5.11")
# # print(s2.__dict__)
# # s3 = Student("Divita",2.5,"3")
# # print(s3.__dict__)
# # s4 = Student("Harshita",30,"5","Pune")
# # print(s4.__dict__)

# # ##  additional info - *args, **kwargs, dictionary k form m ayega kwargs ka o/p
# # class Student():
# #     def __init__(self,nm,ag,hght,cty="Farnborough", *args,**kwargs):
# #         self.name = nm
# #         self.age = ag
# #         self.height = hght
# #         self.city = cty
# #         self.addional_info=kwargs

# # s1 = Student("Sanchita",32,"5.2", rollno=431300, native_place = "Jabalpur" )
# # print(s1.__dict__)
# # s2 = Student("Arpit",34,"5.11", rollno = 12234, native_place= "Indore")
# # print(s2.__dict__)
# # s3 = Student("Divita",2.5,"3", rollno = 12365, native_place = "Indore")
# # print(s3.__dict__)
# # s4 = Student("Harshita",30,"5","Pune",rollno = 14465, native_place = "Jabalpur")
# # print(s4.__dict__)

# # ## additionla info by **args  -tuple ke form m ayega args ka o/p 

# # class Student():
# #     def __init__(self,nm,ag,hght,cty="Farnborough", *args,**kwargs):
# #         self.name = nm
# #         self.age = ag
# #         self.height = hght
# #         self.city = cty
# #         self.rollno=args
# #         self.native_place = args

# # s1 = Student("Sanchita",32,"5.2", 431300, "Jabalpur" )
# # print(s1.__dict__)
# # s2 = Student("Arpit",34,"5.11", 12345, "Indore")
# # print(s2.__dict__)
# # s3 = Student("Divita",2.5,"3", 12365,"Indore")
# # print(s3.__dict__)
# # s4 = Student("Harshita",30,"5","Pune", 14465,"Jabalpur")
# # print(s4.__dict__)

# ####### FAKER LIBRARY -----------------------------------------------
# ## create a faker instance

# # from faker import Faker 

# # class Student():
# #     def __init__(self, nm, job, mob , email, addr ,dob):
# #         self.name = nm
# #         self.job = job
# #         self.phone_no = mob
# #         self.email = email
# #         self.address = addr
# #         self.date_of_birth = dob

# # # create a Faker instance (Faker is a class )
# # fake = Faker()


# # # student list
# # student_list = []
# # for i in range(1,11):
# #     obj = Student(nm=fake.name(), job= fake.job(), mob = fake.phone_number(),
# #                   email = fake.email(), addr=fake.address(), 
# #                   dob = fake.date_of_birth(minimum_age=18,maximum_age=70) )
# #     student_list.append(obj)
# # print(student_list)

# # # this program will give address of name, job etc. but we want data so we will have to create student object

# # ### few functions of faker- generate some fake data
# # # fake.name()
# # # fake.address()
# # # fake.email()
# # # fake.phone_number()
# # # fake.job()
# # # fake.date_of_birth(minimum_age=18,maximum_age=70)

# # ### to check what all functions fo faker has in cmd prompt
# # # print(dir(fake))

# # class student():
# #     def __init__(self, nm, job,dob,mob,email,addr):
# #         self.name = nm
# #         self.job = job
# #         self.date_of_birth = dob
# #         self.phone_number = mob
# #         self.email = email
# #         self.address = addr
    
# # # create Faker instance 
# # from faker import Faker
# # faker = Faker()

# # student_list = []
# # for i in range(1,51):
# #     obj = [student(nm = fake.name(), job=faker.job(),dob=faker.date_of_birth(),mob=faker.phone_number(),
# #                    email=faker.email(),addr= faker.address() )]
# #     student_list.append(obj)
# # print(student_list)

# ## to get data instaed of just memory lcoations, lets create studnet object
# class student():
#     def __init__(self, nm, job,dob,mob,email,addr):
#         self.name = nm
#         self.job = job
#         self.date_of_birth = dob
#         self.phone_number = mob
#         self.email = email
#         self.address = addr

# s1 = student(nm="Sanchita",job="Sr.Software Engineer",dob="23-07-1993",
#              mob="+91 9561626525", email = "s@gmail.com", addr="Farnborough")
# s2 = student(nm="Arpit",job="Sr.Software Engineer",dob="05-08-1991",
#              mob="+91 9551626525", email = "a@gmail.com", addr="Farnborough")

# print(s1.__dict__)
# print(s2.__dict__)

# ## __str__ method
# ## now we want that ki hume bar bar har object ki dictionary print nahi karana hai
# ## so we will define str method which will return the desired o/p, such as name, email or entire dictionary
# ## or print mein hum sirf s1, s2 karenge nor s1.__dict__, s2.__dict__ and so on

# class student():
#     def __init__(self, nm, job,dob,mob,email,addr):
#         self.name = nm
#         self.job = job
#         self.date_of_birth = dob
#         self.phone_number = mob
#         self.email = email
#         self.address = addr
    
#     def __str__(self):
#         # return self.name 
#         # return self.email
#         # return f"{self.name}--{self.address}"
#         return f"{self.__dict__}"

# s1 = student(nm="Sanchita",job="Sr.Software Engineer",dob="23-07-1993",
#              mob="+91 9561626525", email = "s@gmail.com", addr="Farnborough")
# s2 = student(nm="Arpit",job="Sr.Software Engineer",dob="05-08-1991",
#              mob="+91 9551626525", email = "a@gmail.com", addr="Farnborough")

# print(s1)
# print(s2)

# ## lets pass the objects to a list

# class student():
#     def __init__(self, nm, job,dob,mob,email,addr):
#         self.name = nm
#         self.job = job
#         self.date_of_birth = dob
#         self.phone_number = mob
#         self.email = email
#         self.address = addr
    
#     def __str__(self):
#         # return self.name 
#         # return self.email
#         # return f"{self.name}--{self.address}"
#         return f"{self.__dict__}"

# s1 = student(nm="Sanchita",job="Sr.Software Engineer",dob="23-07-1993",
#              mob="+91 9561626525", email = "s@gmail.com", addr="Farnborough")
# s2 = student(nm="Arpit",job="Sr.Software Engineer",dob="05-08-1991",
#              mob="+91 9551626525", email = "a@gmail.com", addr="Farnborough")
# mylist = [s1,s2]
# print(mylist)

# ## now mylist is only returning the address but we want the data 
# ## so we have __repr__ method

# class student():
#     def __init__(self, nm, job,dob,mob,email,addr):
#         self.name = nm
#         self.job = job
#         self.date_of_birth = dob
#         self.phone_number = mob
#         self.email = email
#         self.address = addr
    
#     def __str__(self):
#         print("In str method")
#         # return self.name 
#         # return self.email
#         # return f"{self.name}--{self.address}"
#         # return f"{self.__dict__}"
#         return f"\n{self.__dict__}"
    
#     def __repr__(self):
#         print("In repr method")
#         return str(self) #  + has __add__ , so  __str__, __repr__

# s1 = student(nm="Sanchita",job="Sr.Software Engineer",dob="23-07-1993",
#              mob="+91 9561626525", email = "s@gmail.com", addr="Farnborough")
# s2 = student(nm="Arpit",job="Sr.Software Engineer",dob="05-08-1991",
#              mob="+91 9551626525", email = "a@gmail.com", addr="Farnborough")

# mylist = [s1,s2]
# print(mylist)

# ## now lets go back to faker with all the methods 

# class student():
#     def __init__(self, nm, job,dob,mob,email,addr):
#         self.name = nm
#         self.job = job
#         self.date_of_birth = dob
#         self.phone_number = mob
#         self.email = email
#         self.address = addr
    
#     def __str__(self):
#         # return self.name 
#         # return self.email
#         # return f"{self.name}--{self.address}"
#         return f"{self.__dict__}"

# s1 = student(nm="Sanchita",job="Sr.Software Engineer",dob="23-07-1993",
#              mob="+91 9561626525", email = "s@gmail.com", addr="Farnborough")
# s2 = student(nm="Arpit",job="Sr.Software Engineer",dob="05-08-1991",
#              mob="+91 9551626525", email = "a@gmail.com", addr="Farnborough")
# mylist = [s1,s2]
# print(mylist)

# ## now mylist is only returning the address but we want the data 
# ## so we have __repr__ method

# class student():
#     def __init__(self, nm, job,dob,mob,email,addr):
#         self.name = nm
#         self.job = job
#         self.date_of_birth = dob
#         self.phone_number = mob
#         self.email = email
#         self.address = addr
    
#     def __str__(self):
#         print("In str method")
#         # return self.name 
#         # return self.email
#         # return f"{self.name}--{self.address}"
#         # return f"{self.__dict__}"
#         return f"\n{self.__dict__}"
    
#     def __repr__(self):
#         print("In repr method")
#         return str(self) #  + has __add__ , so  __str__, __repr__

# s1 = student(nm="Sanchita",job="Sr.Software Engineer",dob="23-07-1993",
#              mob="+91 9561626525", email = "s@gmail.com", addr="Farnborough")
# s2 = student(nm="Arpit",job="Sr.Software Engineer",dob="05-08-1991",
#              mob="+91 9551626525", email = "a@gmail.com", addr="Farnborough")

# mylist = [s1,s2]
# print(mylist)


# ## lets go back to faker with all the methods
# ## qk jab humne faker pehle kiya tha or list print karyi thi waha sirf address print ho rhe the
# ## so we needed to understand __repr__ whihc is dependent on __str__ to print data inside the list

# class student():
#     def __init__(self, nm, job,dob,mob,email,addr):
#         self.name = nm
#         self.job = job
#         self.date_of_birth = dob
#         self.phone_number = mob
#         self.email = email
#         self.address = addr
    
#     def __str__(self):
#         print("In str method")
#         # return self.name 
#         # return self.email
#         # return f"{self.name}--{self.address}"
#         return f"{self.__dict__}"
#         # return f"\n{self.__dict__}"
    
#     def __repr__(self):
#         print("In repr method")
#         return str(self) #  + has __add__ , so  __str__, __repr__
    
# #create Faker instance 
# from faker import Faker
# faker = Faker()

# student_list = []
# for i in range(1,11):
#     obj = [student(nm = faker.name(), job=faker.job(),dob=faker.date_of_birth(),mob=faker.phone_number(),
#                    email=faker.email(),addr= faker.address() )]
#     student_list.append(obj)
# print(student_list)

# ## steps to get faker data - it generates fake data as much as you want 
# # 1. create a student class - define the attitbutes and action(method)
# # 2. define __str__ method - return the __init__ methods variable (self.__dict__)
# # 3. define __repr__ method  -return the str method here with self str(self)
# # 4. create faker instannce
# # 5. create student list 
# # 6. initiate a for loop for the number of range you want data to be printed
# # 7. create an obj which consists of all the reuqried information- nm, job etc.
# # 8. append the obj to the list 
# # 9. print your list 
# ## without __repr__ and __str__ methods, only the meomry locations will get printed 
# ## so one by one we learnt the concept of __Str__ and then __repr__ , implemented those 
# ## in student objects. And finally implemeneted in the faker class object 
# print(dir(faker)) - to check what all faker class has available

# ### now in above program, faker is assigning someone else's email address to someone else
# ## so to correct that, lets do some manipulations

# from faker import Faker
# class student():
#     def __init__(self,nm,job,dob,addr,email,mob):
#         self.name = nm
#         self.job = job
#         self.date_of_birth = dob
#         self.address = addr
#         self.email = email
#         self.phone_number = mob  

#     def __str__(self):
#         return f"{self.__dict__}"

#     def __repr__(self):
#         return str(self)

# # faker instance
# faker = Faker()
# student_list = []

# for _ in range(1,3):
#     name = faker.name()
#     obj = student(nm=name,job=faker.job(),addr = faker.address(),email = f"{name}@gmail.com",
#                   mob=faker.phone_number(),dob=faker.date_of_birth(minimum_age=19,maximum_age=70))
#     student_list.append(obj)
# print(student_list)

# ## o/p mein se email address mein name or surname ke eech spaces ko hatana hai
# from faker import Faker
# class student():
#     def __init__(self,nm,job,dob,addr,email,mob):
#         self.name = nm
#         self.job = job
#         self.date_of_birth = dob
#         self.address = addr
#         self.email = email
#         self.phone_number = mob  

#     def __str__(self):
#         return f"{self.__dict__}"

#     def __repr__(self):
#         return str(self)

# # faker instance
# faker = Faker()
# student_list = []

# for _ in range(1,3):
#     name = faker.name()
#     email_id = name.replace(" ",".")
#     obj = student(nm=name,job=faker.job(),addr = faker.address(),email = f"{email_id.lower()}@gmail.com",
#                   mob=faker.phone_number(),dob=faker.date_of_birth(minimum_age=19,maximum_age=70))
#     student_list.append(obj)
# print(student_list)

## now I want to presever this logic to geenrate stucdent data I may need in future 
## so I will envelop it inside a function

# from faker import Faker
# class student():
#     def __init__(self,sid,nm,job,dob,addr,email,mob):
#         self.sid = sid
#         self.name = nm
#         self.job = job
#         self.date_of_birth = dob
#         self.address = addr
#         self.email = email
#         self.phone_number = mob  

#     def __str__(self):
#         return f"{self.__dict__}"

#     def __repr__(self):
#         return str(self)

# # faker instance
# faker = Faker() # global

# def generate_students(num): # pass no. of students you want to print
#     student_list = []

#     for i in range(1,num+1):
#         name = faker.name()
#         email_id = name.replace(" ",".") # replace method
#         obj = student(sid=i,nm=name,job=faker.job(),addr = faker.address(),email = f"{email_id.lower()}@gmail.com",
#                   mob=faker.phone_number(),dob=faker.date_of_birth(minimum_age=19,maximum_age=70))
#         student_list.append(obj)
#     return student_list

# stds = generate_students(100) # function call
# # print(stds)

# ##  one by one data dega list mein nahi 
# # for i in stds:
# #     print(i)

# ## name starts with S
# # for i in stds:
# #     if i.name.startswith("C"):
# #         print(i)    

# ## surname starts with B
# # for i in stds:
# #     if i.name.split()[1].startswith("B"):
# #         print(i)
# ## explanation
# # split() - name or surname k beech se split ho jayega
# # [1] - split k bad uska first (name Surname), name is 0th and surname is 1st
# # startswith B

# ## instead of doing above, functions bana do sabke
# ## function for name starts with any letter

# # ## get_std_with_name_startswith_a
# # def get_std_with_name_startswith_A():
# #     for i in stds:
# #         if i.name.startswith("A"):
# #             return i 
# # stds_a = get_std_with_name_startswith_A()
# # print(stds_a)

# # ## get_std_age_more_than_20years

# import datetime
# today = datetime.date.today() # today() = (2025, 09, 04)
# # print(today) # 2025-09-04
# # print(repr(today)) # datetime.date(2025, 9, 4)


# def get_std_age_more_than_20years():
#     for i in stds:
#         years = today.year - i.date_of_birth.year
#         if (today.month,today.day)<(i.date_of_birth.month,i.date_of_birth.day):
#             years-=1  # years= year-1
#         if years<20:
#           print(years)
#           print(i)

# get_std_age_more_than_20years()


