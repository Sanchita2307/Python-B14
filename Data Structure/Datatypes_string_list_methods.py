# # JOIN- LIST TO STRING CONVERSION 

# list = ["a","b","c","d"]
# s1 = "".join(list)
# print(s1)

# # "" is empty string.
# # o/p = abcd

# list = ["a","b","c","d"]
# s1 = " ".join(list)
# print(s1)

# # " " empty string with a space
# # o/p = a b c d

# list = ["a","b","c","d"]
# s1 = "-".join(list)
# print(s1)

# #  "-"  string with a hyphen
# # o/p = a-b-c-d

# # list = ["a","b","c","d",123]
# # s1 = "".join(list)
# # print(s1)

# # string and int can't be joined 
# # TypeError: sequence item 4: expected str instance, int found

# list = ["a","b","c","d","123"]
# s1 = "".join(list)
# print(s1)

# this will work becasue we have taken 123 as character/str and not int
# o/p - abcd123

# LIST - STRING TO LIST CONVERSION
# s1 = "abcd"
# print(list(s1))

# # REPLACE - TO REPLACE ANY WORD
# a = "Do you also want me to show real-world web application"
# print(id(a))
# print(a)
# s1 = a.replace("show","see")
# print(id(s1))
# print(s1)
# # a is diff. string , s1 is diff. both will have diff memory location

# # FORMAT - fill in the blanks
# new = "Hi, this is {}... I'm here to teach you {}"
# print(new.format("Sanchita","cooking"))

new = "Hi, this is {}... I'm here to teach you {}, you show me {}"
print(new.format("Sanchita","Show","demo"))

# # without using format and taking user input
# user_inp1 = input("Enter the value ")
# user_inp2 = input("Enter the value ")
# new = f"Hi, this is {user_inp1}.... I'm here to teach you {user_inp2}"
# print(new)

# FIND- finds index
# a = "Do you also want me to show real-world web application"
# print(a.find("D"))
# print(a.find("Do")) # same as D
# print(a.find("-Z")) # -1, if char isn't present gives -1
# print(a.find("1")) # -1
# # print(a.find(1)) # TypeError: find() argument 1 must be str, not int
# print(a.find("o",2,5)) # 2 se leke 5 tak ke beech k o ka index . first occurenece will be considered

# # SPLIT- converts a string into list 
a = "Do you also want me to show real-world web application"
a1 = a.split() # by defualt space se split hoha
print(len(a1)) # to check how many elements present in the lisy, this could be used
print(a1)

a = "Do-you also-want me to-show real-world web-application"
a1=a.split("-")
print(a1) # o/p - ['Do', 'you also', 'want me to', 'show real', 'world web', 'application']


# # DIR- gives the methods AVAIALBLE FOR ANY DATATYPE LIKE STIRNG
# print(dir(a))

# 'capitalize', 'casefold', 'center', 'count', 'encode', 'endswith',
# 'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum', 
# 'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier', 'islower', 
# 'isnumeric', 'isprintable', 'isspace', 'istitle', 'isupper', 'join', 'ljust', 'lower', 
# 'lstrip', 'maketrans', 'partition', 'removeprefix', 'removesuffix', 'replace', 'rfind', 
# 'rindex', 'rjust', 'rpartition', 'rsplit', 'rstrip', 'split', 'splitlines', 'startswith',
# 'strip', 'swapcase', 'title', 'translate', 'upper', 
# 'zfill'


# s1=" hi,how are you "
# print(s1.capitalize())  # will capatalize first word

# # to trim down spaces
# print(s1.strip()) # both Right left
# print(s1.lstrip()) # left
# print(s1.rstrip()) # right

# TO CHECK THE TYPE OF STRING -isalpha() isalnum()

s1= "hi,how are you"
s2 = "Hello123"
s3= "1234"
s4 = "Hello!"
s5 = "12345 "
s6 = "Hello"
s7 = 1234
print(s3.isnumeric())
print(s5.isnumeric())

# print(s1.isalnum()) # False
# print(s2.isalnum()) # True
# print(s3.isalnum()) # True
# print(s4.isalnum()) # False
# print(s5.isalnum()) # False due to space
# print(s6.isalnum())

# print(s1.isalpha()) # False
# print(s2.isalpha()) # False
# print(s3.isalpha()) # False
# print(s4.isalpha()) # False
# print(s5.isalpha()) # False
# print(s6.isalpha()) # True

# to check identifier is valid or not- isidentifier()
# print("Hello".isidentifier())

# # isdecimal()
# print(s3.isdecimal())

# # WHEN YOU MAKE ANY CHANGES IN THE LIST, A NEW STRING IS MADE AND  NEW MEMORY LOCATION IS ASSIGNED 
# # FOR THAT MATTER ALL THE IMMUTABLE DATATYPE HAS THE SAME BEHAVIOUR

# # ***** LIST METHODS ******
# # WHEN YOU MAKE ANY CHANGES IN THE LIST, MEMORY LOCATION WILL BE SAME
# # pehle operation perform karo fir print karo while string m directly print krdete the
# l1=[10,20,30,40]
# print(dir(l1))

# # 'append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort'
# print(l1,id(l1),type(l1)) #[10, 20, 30, 40] 2243501842624 <class 'list'>

# print(l1[0])
# print(l1[1])
# # print(l1[8]) #index error 

# # KISS = KEEP IT SIMPLE STUPID PRINCIPLE
# # LIKE INDEX PRESENT NHI H TO INDEX ERROR DEGA IMILARLY TYPE AND VALUE FOR RELEVANT ERRORS

# l1[0] = 100
# print(l1)
# print(l1,id(l1),type(l1)) # [100, 20, 30, 40] 2243501842624 <class 'list'>
# # memory location same after changing element at index 0

# # append()- ADDING VALUE AT LAST
# print(l1.append(20)) #None aayega correct way to do

# l1.append(20)
# print(l1)

# l1.append(60)
# print(l1)

# l1.append(50)
# print(l1)

# l1.append("abcd") # as it is add karega not slice karke  [100, 20, 30, 40, 20, 20, 60, 50, 'abcd']
# print(l1)

# l1.append([1,2,3]) # as it is ad krega [100, 20, 30, 40, 20, 20, 60, 50, 'abcd', [1, 2, 3]]
# print(l1)

# l1.append({1:"a",2:"b"})
# print(l1)

# l1.append({1,5,6})
# print(l1)

# l1.append((1,2,3,4))
# print(l1)

# # extend() - only iterables are allowed
l1=[10,20,30,40]
# l1.extend("abcd") # chars dal dega not a string. slice karke [10, 20, 30, 40, 'a', 'b', 'c', 'd']
# print(l1)

# l1.extend([1,2,3]) # [10, 20, 30, 40, 'a', 'b', 'c', 'd', 1, 2, 3]
# print(l1) 

# l1.extend({1:"A",2:"B"}) # keys dal dega not the entire list
# print(l1)

# # count() - counts given  element
# print(l1.count(20))

# # clear() - list ke leements clear kar dega but empty list rahega.. i.e. memory location 
# l1.clear()
# print(l1) # []

# print(l1.clear()) # None qk kuch nahi hai andar

# del l1
# print(l1) # name error qk l1 delete ho chuki hai del empty dictionary nahi rakhta object hi delete krega

# # sort() - sorting #only of numbers
# # BUBBLE SORT ALGORTITHM USE KARTA HAI sort() 1st with 2nd to first bada hai to wo dusre pe chala jayga 
# # and so on to jab string aygea to comparison hi nahi hopayega or typeerror
# l2 = [45,70,10,20,30]
# # print(l2.sort()) # None dega pehle operation perform karo fir print karo while string m directly print krdete the
# # as see below
# l2.sort()
# print(l2)

# # l2 = [40,50,10,20,80,"abc"]
# # l2.sort() #TypeError: '<' not supported between instances of 'str' and 'int'
# # print(l2)

# # sorting in descending order
# l2.sort(reverse=True)
# print(l2)

# # reverse() -just reverses the string. so heterogenous data is allowed qk reverse karna haiand no comparison
# l2.reverse()
# print(l2)

# # pop() - last item is popped/removed by default if index is not given
# l2.pop()
# print(l2)

# # given index 2 element is rmeoved 
# l2.pop(2)
# print(l2)

# # IndexError: pop index out of range
# # l2.pop(7)
# # print(l2)

# removed_element = l2.pop() 
# print(l2)
# print(removed_element)

# removed_element=l2.pop(-2)
# print(l2)
# print(removed_element)

# l2= [1,2,3,4,5,6,7,"a"]
# l2.pop("a") # it only accepts integer so no value shall be passed. .TypeError: 'str' object cannot be interpreted as an integer
# print(l2)

# remove()
l3 = [1,2,3,4,5,6,"abc"]
# # l3.remove() # TypeError: list.remove() takes exactly one argument (0 given)
# # print(l3)

# # correct way
# l3.remove(1)
# print(l3)

# l3.remove("abc")
# print(l3)

# # del
l3 = [1,2,3,4,5,6,"abc"]
# del l3[0] # index 0 
# print(l3)
l3.pop(0)
print(l3)


# # insert() - Index+value
# # l3[0] = 400
# # i don;t want any vlaue to be replaced so insert

# l3.insert(5,"Python")
# print(l3)

# # index()

# l3 = [1,2,3,4,5,6,"abc"]
# # print(l3)
# # print(l3.index(2))

# # #slicing - start:stop:stepsize
# # print(l3[::]) # prints entire string
# # print(l3[:]) # prints entire string
# # print(l3[::-1]) # reverses the string
# print(l3[:-1]) # reverses the string
# print(l3[0:45]) # 0  se leke jaha tak index available h o/p dega. 45 deo ya 100 dedo

# # copy()
# l1=[1,2,3,4,5,6 ]
# l2=l1.copy() # mem diff
# l3=l1.copy() # mem diff 
# print(l1,id(l1))
# print(l2, id(l2))
# print(l3,id(l3))

# # clone()
# l2=l1[::] # l2=l1.copy()
# l3=l1[::] #
# print(l2, id(l2)) 
# print(l3,id(l3))

# jo bhi main changes l1 m karungi usse l2 l3 ko koi fark nahi pdega memoery locations are diff.

##### SHALLOW COPY DEEP COPY
# l1=[10,20,30,40,["a","b","c"]]
# print(l1[4])
# print(l1[4][1])
# print(l1[4][2])
# # print(l1[4][3]) # our of index


# l1=[10,20,30,40,["a","b","c"]]
# l2=l1

# print(l1, l2, id(l1), id(l2)) #memory location same

# l1[4][0]="A" # only the 0 index element of inner list of l1 will be chnaged. Changes won't refelct in l2, memory lcoation same
# print(l1,l2,id(l1),id(l2))
# print(l1[4],l2[4],id(l1[4]),(id(l2[4]))) # memory location is still sam
# # becuase whatever change is done in one of the lists nested list, in case of
# # ALIS it will reflect in all the lists

# changing in outer list
# l1=[10,20,30,40,["a","b","c"]]
# l2=l1

# print(l1,l2,id(l1),id(l2)) # same memory location

# l1[0] = "A"
# print(l1,l2,id(l1),id(l2)) # same memory location

# ### Using copy() function
# l1=[10,20,30,40,["a","b","c"]]
# l2=l1.copy()

# print(l1,l2,id(l1),id(l2)) # memeory location diff qk 1 list k changes dusre mein refelct nahi honge

# l1[0]=100
# print(l1,l2,id(l1),id(l2)) # memoy location diff, index 0 value changed fpr list 1
# print(l1[4],l2[4],id(l1[4]),id(l2[4])) # priting inner lists and thier memry locations
# so even if we make changes in the outer list, inner list memeory lcoation will remain same in case o copy

# ### Using Cloning ::
# l1=[10,20,30,40,["a","b","c"]]
# l2=l1[::]
# print(l1,l2,id(l1),id(l2)) # memroy location diff

# l1[0]=200
# print((l1,l2,id(l1),id(l2)))
# print((l1,l2,id(l1[4]),id(l2[4]))) # inner list has same mem location

# l1[4][0]="A"
# print((l1[4],l2[4],id(l1[4]),id(l2[4]))) # inner list ka mem location same rahega. Jo bhi change ek list ke
# inner list m karoge wo sare cloned or copied list mein reflect honge
# only outer lits ke changes alag alag hone jisme kiya bus usme hi hoga in case of copy and clone qk mem loc dff

# THATS WHERE WE NEED DEEP COPY
import copy # we don't have separate deepcopy method with list so we import 

# l1=[10,20,30,40,["a","b","c"]]
# l2=copy.deepcopy(l1)  

# print(id(l1),id(l1[4])) # inner list k mem loc is diff
# print(id(l2),id(l2[4])) # inner list ka mem loc is diff

# l1[4][0]="A"
# print(l1[4],l2[4]) # yaha par changes sirf l1 ki nested list mein hoinge qk mem loc is diff

# l1=[10,20,30,40,["a","b","c",[100,200,300]]]
# print(l1)
# print(l1[4][3])

# l2=copy.deepcopy(l1)
# print(l2)
# print(id(l1),id(l2))

# print(id(l1[4][3]), id(l2[4][3])) # diff memory locations

l1= [1,2,3,[4,5,6]]
l2 = l1.copy()
l3= l1[::]
l4 = l1
print(l1,l2,l3)
print(id(l1),id(l2),id(l3),id(l4))
print(id(l1[3]),id(l2[3]),id(l3[3]),id(l4[3])) # same me locatocation
l1[3][0] = "a" 
print(l2,l1)

# import copy
# l2 = copy.deepcopy(l1)
# print(l1,l2)
# print(id(l1),id(l2))
# print(id(l1[3]),id(l2[3])) # diff mem location
# l1[3][0] = "a"
# print(l2,l1)

###### SHALLOW COPY----  WHERE MEORY LOCATION OF THE NESTED(INNER) LIST WILL REMAIN SAME
# IRREPSECTIVE OF THE FACT CHANGES ARE MADE IN THE OUTER LIST
# BELOW ARE THE METHODS OF SHALLOW COPY
# ALIS- l2=l1 , MEMORY LOCATION SAME, INNER LIST MEMPRY LOCATION SAME, QK EK M KIYE CHANGES ABME REFLECT HONGE
# COPY- l2=l1.copy(), MEMORY LOCATION DIFF, INNER LIST MEM LOC IS SAME, QK EK M KIYE CHANGES ABME REFLECT HONGE
# CLONE- l2=l1[::], MEMORY LOCATION DIFF, INNER LIST MEM LOC IS SAME, QK EK M KIYE CHANGES ABME REFLECT HONGE

### MEMORY LOCATION OF NESTED LIST WILL BE SAME IF YOU DO COPY/CLONING


