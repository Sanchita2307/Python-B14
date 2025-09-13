# Create a list of 5 fruits and print the second and last fruit.
# fruits = ["Mango","Banana","Apple","Kiwi","Strawberry"]
# print(f"Second fruits:- {fruits[1]} \nLast Fruits:- {fruits[-1]}")

# # Append "Mango" to a list of fruits and print the updated list.
# fruits.append("Mango")
# print(fruits)

# # Write a program to find the length of a list.
# print(f"length: -{len(fruits)}")

# # Replace the third element in a list with "Banana".
# fruits[2]="Banana"
# print(fruits)

# # Check if "Apple" is present in a list or not.
# if "Apple" in fruits:
#     print("Present")
# else:
#     print("Not present")
    
# Write a program to find the largest and smallest number in a list.
mylist = [1,2,10,45,90,3,4,6,1,2]
# print(f"Smallest number is:- {min(mylist)},\nLargest number is:- {max(mylist)}")

# # Reverse a list without using the reverse() function.
# print(mylist[::-1])

# # Count how many times a number appears in a list.
# print(mylist.count(1))

# Write a program to remove duplicates from a list.
# myset = set(mylist)
# unique_list = list(myset)
# print(unique_list)
## or
mylist = [1,2,10,45,90,3,4,6,1,2]
new_list = []
for num in mylist:
    if num not in new_list:
        new_list.append(num)
print(new_list)

# Sort a list in ascending and descending order.
# unique_list.sort()
# print(unique_list) # ascending order
# unique_list.sort(reverse=True) # descending order
# print(unique_list) 

# Write a program to find the second largest number in a list.
numbers = [1,2,3,1,10,4,5,6,11]
# set_numbers = set(numbers)
# unique_numbers = list(set_numbers)
unique_numbers = list(set(numbers))  # set will take unique data, then reconvert to list
unique_numbers.sort() # sort list in ascending order
if len(unique_numbers)>=2:
    print(f"{unique_numbers[-2]} is the second larget number")

# Flatten a nested list (e.g., [[1,2],[3,4],[5]] → [1,2,3,4,5]).

# Rotate a list by k positions (e.g., [1,2,3,4,5] rotated by 2 → [4,5,1,2,3]).
mylist1 = [1,2,3,4,5]


# Find the intersection of two lists (common elements).
list1 = [1,2,3,4,6,5,7,8]
list2 = [10,20,230,40,2,3,4,5]
set1 = set(list1)
set2 = set(list2)
set_intersection = set1.intersection(set2)
list_intersection = list(set_intersection)
print(f"Intersection of the lists:- {list_intersection}")

# Convert a list of integers into a single integer (e.g., [1,2,3] → 123).
integers = [1,2,3]
integers_to_string = map(str,integers) # ["1","2","3"]
integer = "".join(integers_to_string) # joining  the letters "1", "2" and "3"
print(integer)

