##### TUPLE PACKING UNPACKING #####
## any comma separated valu assigned to any any variable is a tuple. paranthesis are optional

# t1=(10,20,30)
# print(t1)
# print(type(t1))

# t2=10,20,30
# print(t2)
# print(type(t2))

# # integers
# t3=10
# print(t3)
# print(type(t3))

# # integer
# t4=(10)
# print(t4)
# print(type(t4))

# # tuple
# t5=10,
# print(t5)
# print(type(t5))

# # tuple
# t6=(10,)
# print(t6)
# print(type(t6))

#### tuple unpacking 
# t1=(10,20,30)
# a,b,c=t1
# print(a,b,c)

# # a,b,c,d=t1
# # print(a,b,c,d) #ValueError: not enough values to unpack (expected 4, got 3)

# #### tuple packing
# a=10
# b=20
# c=30
# t2=a,b,c
# print(t2)

# #### TUPLE INSIDE THE LIST
# l1=[10,20,30,("a","b","c")]
# # print(l1)
# # print(l1[3][0])
# # print(l1[3][2])
# # l1[3][0]="AA"
# # print(l1) # TypeError: 'tuple' object does not support item assignment. Since tuple is immutable

# l1[3]="Python" # tuple got replaced by string "Python" inside the list
# print(l1)

# #### LIST INSIDE THE TUPL
# t1=(1,2,3,["A","B","C"])

# t1[0]=10 #TypeError: 'tuple' object does not support item assignment. qk tuple is unmutable
# print(t1)

# t1[3][0]="aa" # element at index 0 of inside list of tuple will chnage , qk list is mutable
# print(t1)

##### LIST COMPREHENSION -------------------------------------------------------------------

## list with for loop
mylist=[] #list()
for i in range(1,51):
    mylist.append(i)
print(mylist)

## list in comprehensive way
mylist=list(range(1,51))
print(mylist)

## alternatively
mylist=[i for i in range(1,51)]
print(mylist)

## a-z in a list
small_letters=[chr(i) for i in range(97,123)]
print(small_letters)

## a-z without comprehension
small_letters=[]
for i in range(97,123):
    small_letters.append(chr(i))
print(small_letters)

## even numbers 1-100
even_numbers=[i for i in range(1,101) if i%2==0]
print(even_numbers)

# Create a list of squares of numbers from 1 to 10.
numbers=[i for i in range(1,11)]
print(numbers)

# Generate a list of even numbers between 1 and 20.
even_num=[i for i in range(1,21) if i%2==0]
print(even_num)

# Convert all characters of the string "python" into a list.
list=[i for i in "python"]
print(list)

# Given a list of words, return a list with their lengths.
list=["apple","banana","cherry"]
length_list=[len(list) for i in list]
print(length_list)

# Given a sentence, create a list of all words in lowercase.
text = "Python List Comprehension Practice"
words=[i.lower() for i in text.split()]
print(words)

# Create a list of numbers from 1 to 30 that are divisible by 3.
list_3=[i for i in range(1,31) if i%3==0]
print(list_3)

# Extract all vowels from the string "comprehension".
list=[i for i in "comprehension" if i in ["a","e","i","o","u"]]
print(list)

# Given a list of numbers, create a new list containing "Even" if the number is even and "Odd" if the number is odd.
nums = [1, 2, 3, 4, 5, 6]
even_odd = ["Even" if i%2==0 else "Odd" for i in nums ]
print(even_odd)

#### SET COMPREHENSION ----------------------------------------------------

# Create a set of squares of numbers from 1 to 10.
square={i**2 for i in range(1,11)}
print(square)

# From a list of numbers, build a set of even numbers.
nums = [1, 2, 2, 3, 4, 4, 5, 6]
set_nums={i for i in nums if i%2==0}
print(set_nums)

# Given a string "banana", create a set of all unique characters.
unique={i for i in "banana"} #set only keeps unique values
print(unique)

# Generate a set of numbers between 1–20 that are divisible by 3.
set_3={i for i in range(1,11) if i%3==0}
print(set_3)

# Convert a list of words into a set of lowercase words.
words = ["Apple", "Banana", "APPLE", "Cherry"]
lower_set_words= {i.lower() for i in words}
print(lower_set_words)

# From a list of names, create a set of names that start with the letter "A".
names = ["Alice", "Bob", "Angela", "Tom", "Arjun"]
starts_with_A={i for i in names if i.startswith("A")}
print(starts_with_A)

# From the sentence "Set comprehensions are powerful", extract all consonants.
consonents={i for i in "Set comprehensions are powerful" if i not in ["a","i","o","u"]}
print(consonents)

# Given a list of numbers [1,2,3,4,5,6,7,8,9,10], 
# create a set with "Square" if the number is a perfect square, otherwise "Not Square".


# Create a set of words from a sentence that have more than 3 letters.

# Build a set of all numbers between 1–50 whose square ends with digit 1.

# Given two lists, create a set of elements that are in either list but not in both (symmetric difference).

# a = [1, 2, 3, 4]
# b = [3, 4, 5, 6]


# From a paragraph, extract a set of all unique words ignoring case.

# Build a set of all (x, y) pairs such that x ∈ {1,2,3} and y ∈ {1,2,3} but x != y.

# From a matrix (list of lists), create a set of numbers that are multiples of 3.

# matrix = [[2,3,4],[6,7,9],[12,15,17]]


#### DICTIONARY COMPREHENSION----------------------------------------------------
## achive this- d1={"a":"A","b":"B"}

# d1={}

# d1= {"a":"A","b":"B","c":"C"}
# for i in range(1,27):
#     d1[chr(96+i)]=chr(64+i)
# print(d1)

# d1 = {chr(96+i):chr(64+i) for i in range(1,27)}
# print(d1)

# or
# d1 = {chr(97+i):chr(65+i) for i in range(0,26)}
# print(d1)

##### -----------------------------------------------------------
outer_list = [[1,2,3],[4,5,6],[7,8],[9],[]]
flattened_list = []
for inner_list in outer_list:
    for j in inner_list: 
        flattened_list.append(j)
print(flattened_list)

### explaination
# for inner_list = [1,2,3]
# j in innner_list = j in [1,2,3], flattened_list.append(1), flattened_list.append(3), flattened_list.append(3), 
# for inner_list = [1,2,3], inner loop complete hua

# for inner_list = [4,5,6]
# same
# and so on until the last element of the outer_list 

##******************** now this was about only 2 nested lists but what if one more or more nested lists come into picture
## as see below: park this question currnetly until function and recursive functions are covered 
# outer_list = [[1,2,3,["a","b","c"]],[4,5,6], [7,8,9]]
##############################################################################################

## 
mylist = [ i for i in range(1,51) if i%3==0 and i%5!=0]
print(mylist)

## unique characters from the Words excluding vowels
Words = ["hello","world","python","comprehension"]
unique_chr = { i for i in Words if i not in "aeiou"}
print(unique)
