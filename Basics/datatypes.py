##Datatypes
# numeric
    # integer
    # float
    # complex number

# sequence
    # string
    # list
    # tuple
    # set
    # frozenset
    # range
    # bytes
    # bytearray

# mapping
    # dictionary

# boolean

# NoneType


#1.integer datatype
a=1
a=12345
a=50000

#2.float datatype
a=1.5
a=12345.5
a=123456.12345

#3.complex number
a=1+2j

#4.string - single, double, triple quotes allowed
a="abcdef"
a='abcdef'
a='''abcdef'''

#5.list 
a=[1,2,3,4,5,6,7] #square bracket
a=[1,2,"a","b","abc",1.25,1+2j]

#6.tuple
a=(5,4,3,2,3,1) #round bracket
a=(1,2,3,3,5,6.8,"bgq",2+3j)

#7.set
a={1,2,4,5,1.34,"nmq",2+8j} #curly bracket

#8.dictionary - curly bracket, key value pair
a={"Name":"Sanchita","Surname":"Jain","EmailID":"san@gmail.com","EmpID":431300,"Sal":6500000.45}
a={"Player":"Virat","Sport":"Cricket","Residence":"UK","Match":"WC","Run":68}

#9.boolean
a=True
a=False

#10.NoneType
a=None

#11.range object
a=range(1,10) #range object 1,2,3,4,5,6,7,8,9 #last value will be excluded 

#12.bytes object
a=bytes([1,2,3])

#13.bytearray object
a=bytearray([1,2,3])

#14.frozenset object
a=frozenset([1,2,3])

# Properties of datatype
# 1. LIST
 # 1. Represented in square brackets
 # 2.Mutable -changable. Data inisde it can'tbe changed/deleted/updated etc.
 # 3.Index based operation, slicing allowed 
 # 4.Ordered collection
 # 5.Allows duplciates
 # 6.Can contain homogenous and heterogenous data

mylist= [1,2,"abc",3,5,10.5,True]
print(mylist)
print(mylist[0])
print(mylist[0:4]) #slicing
print(mylist[-5:-1]) #backward indexing
print(mylist[-1:-5]) # won't work this way will give empty list as it traverse in foward direction

print(type(mylist))

mylist[1]=500
print(mylist)

# IndexError: BELOW WILL GIVE IndexError: list assignment index out of range
# mylist[7]=600
# print(mylist)
# THIS WILL GIVE INDEX ERROR AS WE HAVE TRIED MODIFYING THE VALUE AT INDEX 7 THAT DOESN'T EXIST


# 2. TUPLE
 # 1.Represented in round brackets/paranthesis    
 # 2.Immuatable
 # 3.Index based operation
 # 4.Ordered collection
 # 5.Allows duplciates
 # 6.Can contain homogenous and heterogenous data 

mytuple=(1,2,3,5.4,"abc",False)
print(mytuple)
print(type(mytuple))


# 3. Set
 # 1.Represented in curley bracket
 # 2. mutable
 # 3. no indexing, no slicing
 # 4. unordered collection of data (everytime you run it, you will get a different postion of data in o/p)
 # 5. Can contain homogenous and heterogenous data but it can't contain mutable
 #   like LIST in it.

myset={1,2,3,4.5,"abc",2000,False}
print(myset)
print(type(myset))

myset.add(200)
print(myset) #it will be added at a new position in every run 
# as it is unorder collection datatype and has no defined index

# 4. DICTIONARY
 # 1. curly brackets with key-value pairs
 # 2. mutable
 # 3. ordered collection
 # 4. keys must be unique and immutable data types
 # 5. no indexing
  

mydict={"Name":"Sanchita","Name":"Jain","EmpID":431300,"Sal":6500000.45}
print(mydict)

#this dict has 2 keys with the same name "Name" so the output will take key
# of the first instance but the value of the second instance as the value gets overridden

print(type(mydict))

# mydict("Name")="Arpit"
# print(mydict)

# mydict("EmpID")=234
# print(mydict)

#both will give sytnax error

def func1():
  print("Hi")
  def func2():
     print("Hello")
     def func3():
        print("Bye")
     func3()
  func2()
func1()