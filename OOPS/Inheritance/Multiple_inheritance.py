## Multiple Inheritance ##
## follow C3 lineraizarion algorithm - pehle left class mein check karo, left mein nahi to right mein check karo

# class A:
#     def m1(self):
#         print("In A-m1")

# class B:
#     def m1(self):
#         print("In- B m1")

# class C(A,B):
#     def m1(self):
#         print("In C-m1")

# obj= C()
# obj.m1()

# ## Now, it will go to A to checkthe method m1, becuase MP follows c3-linearization- cover left first
# class A:
#     def m1(self):
#         print("In A-m1")

# class B:
#     def m1(self):
#         print("In- B m1")

# class C(A,B):
#     pass
#     # def m1(self):
#     #     print("In C-m1")

# obj= C()
# obj.m1()

## ab right(B) wale k pass jayega qk left(A) ke pass m1 method nahi hai
# class A:
#     pass
#     # def m1(self):
#     #     print("In A-m1")

# class B:
#     def m1(self):
#         print("In- B m1")

# class C(A,B):
#     pass
#     # def m1(self):
#     #     print("In C-m1")

# obj= C()
# obj.m1()

# ## Attribute error
# class A:
#     pass
#     # def m1(self):
#     #     print("In A-m1")

# class B:
#     pass
#     # def m1(self):
#     #     print("In- B m1")

# class C(A,B):
#     pass
#     # def m1(self):
#     #     print("In C-m1")

# obj= C()
# obj.m1()

# HIERARCHY AS SEE BELOW
# object
# /    \
# A      B
#   \  /
#     C

## C ka left parent A, right parent B
## A ka parent Object, B ka parent bhi object
## C pehle A ke pass check karega waha nahi to wo B ke pass check karega.
## ab dono mein nahi to wo object k pass cjeyga

##
# class Father():
#     pass
#     # def height(self):
#     #     print("Height is 5.11")

# class Mother():
#     def complexion(self):
#         print("Complexion is fair")

#     # def height(self):
#     #     print("Height is 5.3")

# class Child(Father, Mother):
#     pass

# obj = Child() # Child class instance 
# obj.height() # attirbute error if we do not establish any relation with Father
# # obj.complexion() #  Mpother class method
# # obj.height() method pehle Father ke pass check karega qk left side class hai wo. or waha avialble h to print kar dega
# # now we commented the Father's height(), so it will go to Mother, the right hand side class
# # ab dono ki methods ko comment kardiya, so it will go to object class and give AttributeError: 'Child' object has no attribute 'height'

##
# class Father():
    
#     def height(self):
#         print("Height is 5.11")

#     def interest(self):
#         print("Driving")

# class Mother():
#     def complexion(self):
#         print("Complexion is fair")

#     def height(self):
#         print("Height is 5.3")
    
#     def interest(self):
#         print("Cooking")

# class Child(Father, Mother):
#     pass
#     # def interest(self):
#     #     print("Dancing")

# obj = Child() 
# obj.interest() # child ke pass method hai to wahi print karega won't go to parents 
# # now child doens't have interest() method to usne Father se leliya

## Parent Class/Base class/Super class , Child class/inheriited class/derived class
## Calling parent's constructors in the child class
# class Engine():
#     def __init__(self,hp,bs_ser="BS6"):
#         self.horsepower=hp
#         self.bs_series = bs_ser
#         print("Initialized engine..") # if we haven't called naything just created isntance only this will be printed qk jaisehi obj banta hai constructer call hota hai or child k pass consturctor nahi to wo left parent ka constructe k print krega

#     def start(self):
#         print("Engine started....")
        

# class Wheels():
#     def __init__(self,wc):
#         self.wheels_count = wc
#         print("Initialised wheels..")

#     def rotate(self):
#         print("Wheels started...")
        
# class Car(Engine,Wheels):
#     def __init__(self,horspwr,whe_count,brand_nm,prc):
#         # super().__init__(horspwr) # First preference is Engine so Engine ka constucrtor call hoga- Engine class ka constructor call hoga qk wo left parent hai
#         # super().__init__(whe_count) # can't be done this way qk wo left parent k pass hi whe_count dhundehga
#         Wheels.__init__(self,whe_count) # Explicitly calling Wheel's init - Class will be used to call right parent constructor
#         Engine.__init__(self,horspwr) # lets do this way to avoid confusion
#         self.brand_name = brand_nm # Car class k instance variable
#         self.price = prc # 

#     def drive(self):
#         self.start()
#         self.rotate()
#         print(f"{self.brand_name} is driving smoothly !")


# # obj = Car() # 4 positional arguments missing
# obj = Car("1500 CC",4,"Tata Nexon","15 lacs") 
# obj.drive()

# super().__init__(horspwr) khudse temporary object create karega while
# this way-Engine.__init__(self,horspwr)  we're exlpictilty calling the class's consturctor
# jaise hi object bnega consturtors of parnets will be called and their op willget printed 
# obj.drive() will clal drive() method of Car and so the o/p will get rpinted
# if we don't call drive(), only parnets constructors whihc we have called in the child wll get printed
# super().__init__(horspwr)/Engine.__init__(self,horspwr) is equivalent to self.horsepower=hp
# Wheels.__init__(self,whe_count) is quivalent to  self.wheels_count = wc
# We have kept logics segreragated so that the current class doesn't get so lengthy
# We're only calling its methods/constructers in the current/child class to keep it simple
# We may add more methods to parent classes and will call them in child class 

# class A:
#     def show(self):
#         print("A")

# class B:
#     def show(self):
#         super().show()
#         print("B")

# class C(B):
#     def show(self):
#         super().show()
#         print("C")

# class D(B, C):
#     def show(self):
#         super().show()
#         print("D")

# obj = D()
# # obj.show()

# class A:
#     def m1(self):
#         print("In A-m1")

# class B():
#     def m1(self):
#         super().m1()
#         print("In- B m1")

# class C(A,B):
#     def m1(self):
#         super().m1()
#         print("In C-m1")

# obj= C()
# obj.m1()


# class A:
#     def m1(self):
#         print("In A-m1")

# class B():
#     def m1(self):
#         super().m1()
#         print("In- B m1")

# class C(B,A):
#     def m1(self):
#         super().m1()
#         print("In C-m1")

# obj= C()
# obj.m1()

# C - B - A - object
# obj.m1() - goes to C class'es m1()
# super().m1() in C goes to left parent B
# then goes to right class A's m1()
# A has no super() calls so it prints the starement thir - In A -m1 and goes back to B
# prints B's statemnt - In B -m1and goes back to C 
# prints C's stament - In C -m1

# class A:
#     def m1(self):
#         print("In A-m1")

# class B(A):
#     def m1(self):
#         super().m1()
#         print("In B-m1")

# class C(A):
#     def m1(self):
#         super().m1()
#         print("In C-m1")

# class D(B,C):
#     def m1(self):
#         super().m1()
#         print("In D-m1")

# obj = D()
# obj.m1()

# mro : D - B - C -A
# obj.m1() - goes to calss D's m1 where super().1() first goes to B and then C
# goes to B - super().m1() , next in MRO
# goes to C - super().m1() , next in MRO
# goes to A, next in MRO, no super method , prints "In- A m1"
# goes back to C, last in hierarchy, prints "In -C m1"
# goes back to B, last in hierachy, prints "In- B m1"
# goes back to D, last in hierachy, prints "In - D m1"

# class A:
#     def m1(self):
#         print("In A-m1")

# class B(A):
#     def m1(self):
#         super().m1()
#         print("In B-m1")

# class C(A):
#     def m1(self):
#         super().m1()
#         print("In C-m1")

# class D(A):
#     def m1(self):
#         super().m1()
#         print("In D-m1")

# class E(C,D):
#     def m1(self):
#         super().m1()
#         print("In E-m1")

# obj = E()
# obj.m1()
# print(E.__mro__)
# # MRO: E - C - D - A - object

# class A:
#     def display(self):
#         print("Class A")

# class B(A):
#     def greet(self):
#         print("Hello from B")

# class C(A):
#     def greet(self):
#         print("Hello from C")

# class D(B, C):
#     pass

# obj = D()
# obj.greet()

# class A:
#     def display(self):
#         print("Class A")

# class B:
#     def display(self):
#         print("Class B")

# class C(A, B):
#     pass

# obj = C()
# obj.display()

# class X: pass
# class Y(X): pass
# class Z(X): pass
# class P(Y, Z): pass

# print(P.mro())

# class A:
#     def m(self):
#         print("A")
# class B(A):
#     def m(self):
#         print("B")
# class C(A):
#     def m(self):
#         print("C")
# class D(B,C):
#     pass
# obj = D()
# obj.m()


# class A:
#     def m(self):
#         print("A")
# class B(A):
#     pass
# class C(A):
#     def m(self):
#         print("C")
# class D(B,C):
#     pass
# obj = D()
# obj.m()

class A:
    def m(self): 
        print("A")

class B(A):
    def m(self): 
        super().m()
        print("B")

class C(A):
    def m(self): 
        super().m() 
        print("C")

class D(B,C):
    def m(self): 
        super().m()
        print("D")

class E(D):
    def m(self): 
        super().m()
        print("E")

E().m()
# E - D : B,C - B-A

# Create classes Printer and Scanner. Make a Copier class inherit both, then implement super() in methods 
# so that calling start() prints all actions in proper MRO order.


class Printer:
    def start(self):
        print("Started-printer")

class Scanner:
    def start(self):
        super().start()
        print("Started-Scanner")

class Copier(Scanner,Printer):
    def start(self):
        super().start()
        print("Started- Copier")

c = Copier()
c.start()
print(Copier.mro())

# o/p- 
# Started-printer
# Started-Scanner
# Started- Copier

# class Printer:
#     def start(self):
#         print("Started-printer")

# class Scanner:
#     def start(self):
#         super().start()
#         print("Started-Scanner")

# class Copier(Printer,Scanner):
#     def start(self):
#         super().start()
#         print("Started- Copier")

# c = Copier()
# c.start()

# o/p - 
# Started-printer
# Started- Copier

# Create classes Singer and Dancer each with a perform() method. 
# Make a Star class inherit both, use super() to call both methods, and print in sequence.

# class Singer:
#     def perform(self):
#         print("Singing..")

# class Dancer:
#     def perform(self):
#         super().perform()
#         print("Dancing...")

# class Star(Dancer,Singer):
#     def perform(self):
#         print("Perfomance begins..")
#         super().perform()
#         print("Performance ends...")

# s = Star()
# s.perform()

# Create a diamond inheritance scenario:

#         A
#        / \
#       B   C
#        \ /
#         D
# Implement a method process() in A.
# Override in B, C, D using super().
# Call D().process() and explain the order of execution.

class A:
    def process(self):
        print("processing-A")

class B(A):
    def process(self):
        super().process()
        print("processing-B")

class C(A):
     def process(self):
         super().process()
         print("processing-C")

class D(B,C):
     def process(self):
         print("Start processing.. ")
         super().process()
         print("processing-D")

D().process()

