import numpy as np

# 1. What is np.bincount()?
# np.bincount() counts how many times each non-negative integer appears in an array.

# In simple words, it calculates the frequency of integer values.

# Suppose an online shopping website collects customer ratings from 1 to 5.

ratings = np.array([1, 2, 3, 3, 4, 4, 4, 5, 5, 5, 5])#[1->0 repitition,2->1,3->2,4->3,5->4]
print(np.bincount(ratings))

# Parameter	        Description
# array 	    One-dimensional array of non-negative integers
# weights	    Optional values to sum for each integer category
# minlength	    Minimum length of the output array

data = np.array([0, 1, 1, 2, 2, 2, 3])
result = np.bincount(data)
print(result)
# [1 2 3 1]

#What happens when numbers are missing?
data = np.array([1, 1, 3, 3, 5])
print(np.bincount(data))
#[0 2 0 2 0 1]

# Using minlength
# Suppose we collect customer ratings, but nobody gives a rating of 4 or 5.

ratings = np.array([1, 1, 2, 3, 3])
print(np.bincount(ratings))
# [0 2 1 2]
print(np.bincount(ratings, minlength=6))
# [0 2 1 2 0 0]

# Using weights — Important for real-world projects
# This is the most useful feature of np.bincount() for data analysis.

ProductID = np.array([1, 2, 1, 3, 2, 1])
Revenue = np.array([500, 800, 700, 400, 600, 300])

#Without weights, we get the number of transactions for each product.
print(np.bincount(ProductID))
# [0 3 2 1]

#With weights, we get the total revenue for each product.
print(np.bincount(ProductID, weights=Revenue))
# [   0. 1500. 1400.  400.]

# Difference between np.unique() and np.bincount()
# You have already learned np.unique(return_counts=True). Both functions can calculate frequencies.

data = np.array([1, 1, 3, 3, 5])
print(np.unique(data, return_counts=True))
# (array([1, 3, 5]), array([2, 2, 1]))

print(np.bincount(data))
# [0 2 0 2 0 1]

# Use np.bincount() when working with reasonably small non-negative integer categories. For large, sparse IDs or string categories, np.unique() is often more suitable.

# Exercise 1 — Basic frequency
data = np.array([0, 1, 2, 2, 3, 3, 3, 4])
# Count the frequency of each integer.
print(np.bincount(data))

# Exercise 2 — Customer ratings
ratings = np.array([1, 2, 3, 3, 5, 5, 5, 5])

# 1. Count the frequency of each rating.
print(np.bincount(ratings))
# 2. Find the most frequently given rating.
# Hint: np.argmax()
print(np.argmax(np.bincount(ratings)))



# Exercise 3 — Product sales

ProductID = np.array([1, 2, 1, 3, 2, 3, 1])
Revenue = np.array([500, 700, 800, 400, 900, 600, 300])

# 1. Count the transactions for each product.
print(np.bincount(ProductID))

# 2. Calculate the total revenue for each product.
print(np.bincount(ProductID,weights=Revenue))

# 3. Find the ProductID with the highest total revenue.
print(np.argmax(np.bincount(ProductID,weights= Revenue)))

# 4. Find the highest total revenue.
print(np.max(np.bincount(ProductID,weights= Revenue)))