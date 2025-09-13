#### set

myset = {10,20,30,40}
# print(dir(myset))

# 'add', 'clear', 'copy', 'difference', 'difference_update', 'discard', 'intersection', 
# 'intersection_update', 'isdisjoint', 'issubset', 'issuperset', 'pop', 'remove', 
# 'symmetric_difference', 'symmetric_difference_update', 'union', 'update'

# # add()
# myset.add(10)
# print(myset) # naya 10 add nahi hoga qk duplicates not allowed 

# # myset.add([10,20,30]) # TypeError: unhashable type: 'list', unhashable==mutable. as it is list add krne
# # # koshish karega add to error
# # print(myset)

# # update()
# myset.update([50,60,70])
# print(myset) # ek ,ek element add krega

# # myset.update(10) #update needs iterable not a numer so TypeError: 'int' object is not iterable
# # print(myset)

# myset.update({"a":10,"b":20}) # keys add kar dega
# print(myset) 

# # clear()
# myset.clear() # empty set 
# print(myset) 

# # discard() - agar value avaialble h to error nahi dega or agar hai to discard kar dega.
# myset=set() # empty set
# myset={10,10,20,30,40}
# myset.discard(10) # 10 dicard ho jyag , {40, 20, 30} . yaha 2 hai 10 but ek hi dikhega  set ko 
# # print karne pe o/p m ek hi 10 dikhayega
# print(myset)

# myset.discard(200)
# print(myset.discard(200)) # o/p is None
# print(myset) 

# # remove()
# myset.remove(200) # KeyError: 200
# print(myset)

# pop() - ek ek kakre random koi element udata jayega jab tak run hoga. isme last se nhi lega
# qk iska unordered collection h
# myset.pop()
# print(myset)

# myset.pop()
# print(myset)

# myset.pop(20) # not valid qk set ka koi index nahi hota or yeh koi index nahi leta h
# print(myset)

# myset1={10,20,30,40}
# myset2={50,60,70,40}

# # myset3=myset1+myset2 # TypeError: unsupported operand type(s) for +: 'set' and 'set'
# # print(myset3)

# # 3 union() will add both the sets
# myset3=myset1.union(myset2)
# print(myset3)

# myset3=myset1-myset2 # myset1 mein myset2 nikalo to 1 mein 10,20,30 hai 2 m nahi h. 40-40 hata do. or baki myset2  
# print(myset3)        # ke nahi chahiye

# # 4 intersect() -  common in both
# myset3=myset1.intersection(myset2)
# print(myset3)

# myset2=myset1.copy()
# print(myset2)
# print(id(myset2),id(myset1)) # mem lo diff

# ##### DICTIONARY, values duplicate ho sakti hai but key unique hhona chahiye
# # so agar 2 same values hai to key pehle wala lega or value oveeride hoek latest wali lega

# d1 = {"Name":"Sanchita", "Age":32,"City":"Pune","Sal":450000,"Name":"Arpit"}
# # print(d1) # 'Name': Arpit lega qk wo override hogya hai but key Name first wala hi leta hai value latest wali
# # print(d1["City"]) # Pune
# # # print(d1["city"]) # KeyError: 'city'

# # # key se value deta hai but value s ekey nahi
# # print(d1["Sanchita"]) # KeyError: 'Sanchita'

# # 2. get()
# print(d1.get("Name"))
# print(d1.get("name")) # None qk name key not available

# print(d1.get("name","Key not avaialble")) # None ke jagah pe hum koi text de sakte hai
# print(d1.get("city","Indore")) # agar city key avaialble nahi hai to Indore de dega

# # 3. Adding a key and value
# d1["Company"]="TechM"
# print(d1)

# # 4. update() -mergin 2 lists
# d2={"Company":"Nagarro","Surname":"Jain","Mobile":123455}
# d1.update(d2)
# print(d1)

# #similary
# d2.update(d1)
# print(d2)

# d1["Name"]="Divita"
# print(d1) # name override ho jayega
# # ek ek karke bhi add kar sakte hai but not good option so ek or dictionray bana lo or add kardo

# # TWO WAYS TO GET VALUE FROM KEY
# # print(d1["Name"])
# # print(d1.get("Name"))
# # TO AGAR KET PRESENT NAHI HAI TO FIRST WALE M KEY ERROR AYEGA OR GET METHOD MEIN NONE AYEGA

# # 5. del 
# del d1["Name"] # all thr keys with "Name" got deleted
# print(d1) 

# # del d1["EmpID"] # KeyError: 'EmpID' 
# # print(d1)

# # 5. keys()
# all_keys=d1.keys()
# print(all_keys)

# # 6. values()
# all_values=d1.values()
# print(all_values)

# # 7. clear() - empty dictionary as o/p
# d1.clear()
# print(d1)

# # 8. copy()
# d1 = {"Name":"Sanchita", "Age":32,"City":"Pune","Sal":450000}
# d2=d1.copy()
# print(d2)

# # 9. setdefault()
# d1 = {"Name":"Sanchita", "Age":32,"City":"Pune","Sal":450000,"Name":"Arpit"}
# print(d1.setdefault("Name","Arpit")) # key present hai to kuch nahi kareag name set nahi krega jo hai wahi dega
# print(d1)

# val=d1.get("Name","Arpit")
# print(val)

# d1.setdefault("Marrital_Status", "Married")
# print(d1)

# print(d1.get("Gender", "Not Available")) # agar "Not Available" nahi likha to None dega retrun m

# d1.setdefault("Genger","M/F") # this will add  new key
# print(d1)

# ## fromkeys() - key bana do abhi ke liye or value sabki None set kr do ya empty strung rakh do " " 
# # values bad m set krenge
# # d1 = {}.fromkeys(["a","b","c","d","e"],None)
# # print(d1) 
# # # o/p -{'a': None, 'b': None, 'c': None, 'd': None, 'e': None}  

# ## items()
# print(d1.items()) # key val pair dega in form of tuple

# key_val_pair = list(d1.items()) # tuples isidethe list
# print(key_val_pair)

# ## pop() - key pass karna pdega to remove
# removed_key = d1.pop("Name")
# print(removed_key)
# print(d1)

# # delete doesn't retun any value of poped item as pop does, we can print the removed_item
# del d1["Age"]
# print(d1)

# # key error when key not present 
# # removed_key = d1.pop("EmpID")
# # print(removed_key)

# # del d1["EmpID"] # yaha bhi key error
# # print(d1)

# ## popitem() - removes last element
# d1.popitem() 
# print(d1)
# d1.popitem()
# print(d1)
# d1.popitem()
# print(d1)
# d1.popitem()
# print(d1)
# d1.popitem() # yaha error dega qk ab dictionary khali hogyi hai
# print(d1) # KeyError: 'popitem(): dictionary is empty'

#### enumerate() -------------------------------------------- 
## gives o/p along with the index

mylist= [1,2,3,4,5,6]
for i in mylist:
    print(i)

# o/p 
# 1
# 2
# 3
# 4
# 5
# 6

for i in enumerate(mylist):
    print(i) 

# o/p 
# (0, 1)
# (1, 2)
# (2, 3)
# (3, 4)
# (4, 5)
# (5, 6)