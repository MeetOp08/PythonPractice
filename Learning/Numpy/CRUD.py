import numpy as np

# 1. What is np.append()?
# np.append() is used to add new elements to an existing NumPy array.

import numpy as np

# rainfall = np.array([120, 150, 180])
# result = np.append(rainfall,200)
# result1 = np.append(rainfall,[200,300,400])
# print(result)
# print(result1)
# print(rainfall)

# data = np.array([
#     [10, 20],
#     [30, 40]
# ])

# #print(np.append(data,[20,50]))#default axis = None so it will return flatten array(1D array)

# new_data = np.array([
#     [30,20],[10,40]
# ])

# print(np.append(data,new_data,axis=0))

# print(np.append(data,new_data,axis=1))  


# #Exercise 1 — Add one element
# rainfall = np.array([100, 200, 300, 400])
# #Add 500 using np.append().
# print(np.append(rainfall,500))

# # Exercise 2 — Add multiple elements
# # Using the same rainfall array, add 500, 600, and 700 together.
# print(np.append(rainfall,[500,600,700]))

# numbers = np.array([10, 20, 30])
# # Append 40 into a variable named result.
# # Print both numbers and result. Explain why their outputs are different.

# result = np.append(numbers,40)
# print(result)
# print(numbers)

# #original array does not change

# # Exercise 4 — Add a row

# data = np.array([
#     [10, 20],
#     [30, 40]
# ])

# print(np.append(data,[[50,60]],axis=0))
# #Exercise 5 — Add a column
# #Using the same data, add a new column containing:
# print(np.append(data,[[50],[60]],axis=1)) 


# #insert
# # 1. What is np.insert()?
# # np.insert() is used to insert new elements into an array at a specific index position.

# data = np.array([10, 20, 30, 40, 50])

# #Exercise 1 — Insert one elementInsert 25 at index 2.
# result = np.insert(data,2,25)
# print(result)

# # Exercise 2 — Insert at the beginning
# result = np.insert(data,0,25)
# print(result)

# # Using the same data, insert 5 at index 0.
# result = np.insert(data,0,5)
# print(result)

# # Exercise 3 — Insert multiple elements
# result = np.insert(data,2,[20,40])
# print(result)

# # Using the same data, insert [25, 27] starting at index 2.
# result = np.insert(data,2,[25,27])
# print(result)

# # Exercise 4 — Insert a row
# numbers = np.array([
#     [10, 20],
#     [30, 40],
#     [50, 60]
# ])

# # Insert a new row [70, 80] at index 1.
# result = np.insert(numbers,1,[70,80],axis=0)
# print(result)

# # Exercise 5 — Insert a column
# result = np.insert(numbers,1,[70,60,80],axis=1)
# print(result)

# # Using the same numbers array, insert a new column containing:[15, 35, 55]at index 1.
# result = np.insert(numbers,1,[15,35,55],axis=1)
# print(result)


# # 1. What is np.delete()?
# # np.delete() removes an element or multiple elements from an array.

# data = np.array([10, 20, 30, 40, 50, 60])

# # Exercise 1: Delete the element 30 using its index.
# print(np.delete(data,2))

# # Exercise 2: Delete both 20 and 50 using their index positions.
# print(np.delete(data,[1,4]))

# # Exercise 3: Delete the last element using negative indexing. Also print the original array to confirm it remains unchanged.
# result=np.delete(data,-1)
# print(result)
# print(data)

# numbers = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])
# # Delete the second row using axis=0.
# print(np.delete(numbers,1,axis = 0))
# # Exercise 5 – Delete a column
# print(np.delete(numbers,1,axis = 1))
# # Using the same array, delete the third column using axis=1.
# print(np.delete(numbers,2,axis = 1))



# Next topic: np.unique()
# 1. What is np.unique()?
# np.unique() finds the unique values in an array and removes duplicates.
# np.unique() removes duplicate values and returns unique values in sorted order by default.
# data = np.array([10, 20, 10, 30, 20, 40, 30])

# result = np.unique(data)
# print(result)

# cities = np.array([
#     "Vadodara",
#     "Surat",
#     "Ahmedabad",
#     "Surat",
#     "Vadodara"
# ])

# print(np.unique(cities))


# numbers = np.array([
#     [10, 20, 30],
#     [20, 30, 40],
#     [10, 40, 50]
# ])

# result = np.unique(numbers)
# print(result)

#By default, np.unique() considers all elements in the 2D array together. It finds the distinct values and returns them as a 1D sorted array.

# Count the frequency of unique values
# Sometimes we don't just want to know which values are unique. We also want to know how many times each value appears.

# For that, np.unique() provides an argument called return_counts=True.

# data = np.array([10, 20, 10, 30, 20, 10, 40])

# values, counts = np.unique(data, return_counts=True)

# count = np.unique(data,return_counts=True)

# print(values)
# print(counts)
# print(count)

# numbers = np.array([
#     [10, 20, 30],
#     [20, 30, 40],
#     [10, 40, 50]
# ])

# values, counts = np.unique(numbers, return_counts=True)

# print(values)
# print(counts)


# data = np.array([10, 20, 10, 30, 40, 20, 50, 30])
# #Exercise 1 – Find unique values 
# print(np.unique(data))


# # Exercise 2 – Count unique values

# # Using the same data array, find:
# # - Unique values.
# # - Frequency of each unique value.

# values,counts = np.unique(data,return_counts=True)
# print(values)
# print(counts)

# numbers = np.array([
#     [10, 20, 10],
#     [30, 20, 40],
#     [10, 40, 50]
# ])

# # Find all unique values. Explain why the output is 1D.
# print(np.unique(numbers))##it returns 1D because i think the values are not repeated so 2D array became 
# #unbalanced like some duplicates values remove so it's size become unbalced.

# # Exercise 4 – Count values in a 2D array
# # Using the same numbers array, find unique values and their frequencies.
# values,counts=np.unique(numbers,return_counts=True)
# print(values)
# print(counts)

# # Exercise 5 – Real-world example
# # Imagine these are the shoe sizes purchased by customers:
# shoe_sizes = np.array([7, 8, 9, 8, 7, 10, 9, 8, 7, 10, 9])

# # Find:
# # 1. All available unique shoe sizes.
# print(np.unique(shoe_sizes))
# # 2. How many times each shoe size appears.
# print(np.unique(shoe_sizes,return_counts=True))

#return_index=True

# data = np.array([10, 20, 10, 30, 20, 40])

# values, indexes = np.unique(data, return_index=True)

# print(values)
# print(indexes)

data = np.array([10, 20, 10, 30, 20, 40, 30])

# Find:
# - Unique values.
# - First index position of each unique value.


values,indexes=np.unique(data,return_index=True)
print(values)
print(indexes)

# Understand first occurrence
numbers = np.array([50, 20, 50, 30, 20, 40, 50])
# Find the first index of each unique value.

values,indexes = np.unique(numbers,return_index = True)

#  Real-world example
product_ids = np.array([201, 202, 201, 203, 202, 204, 203])
# Find:
# - Unique product IDs.
# - First occurrence index of each product ID.

Ids,indexes= np.unique(product_ids,return_index=True)
print(Ids)
print(indexes)


#return_inverse=True

# Exercise 1 – Basic practice
data = np.array([5, 10, 5, 20, 10, 30])
# Find:
# 1. Unique values.
# 2. Inverse indices.
# 3. Reconstruct the original array using values[inverse].

values,inverse = np.unique(data,return_inverse=True)
original = values[inverse]

#Exercise 2 – Understand the inverse indices
numbers = np.array([40, 20, 40, 10, 20, 30])

# Find:
# 1. Unique values.
# 2. Inverse indices.
# 3. Reconstructed original array.


values,inverse = np.unique(numbers,return_inverse=True)
original = values[inverse]

# Exercise 3 – Real-world example
# Imagine these are product category IDs:
category_ids = np.array([101, 102, 101, 103, 102, 104, 101])

# Find:
# 1. Unique category IDs.
# 2. Inverse indices.
# 3. Reconstruct the original category ID array.

IDs,inverse = np.unique(numbers,return_inverse=True)
original = IDs[inverse]
