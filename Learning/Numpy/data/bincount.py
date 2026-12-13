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