import numpy as np

######np.argsort()
data = np.array([50, 20, 80, 10, 60])

# 1. Find the sorted indices using np.argsort().
print(np.sort(data))
print(np.argsort(data))
print(data)
# 2. Use those indices to display the sorted values.
print(data[np.argsort(data)])

sales = np.array([500, 200, 900, 400, 700])
indices = np.argsort(sales)
# 1. Find indices in descending order.
print(np.argsort(sales)[::-1])
# 2. Display sales in descending order.
print(sales[indices][::-1])

names = np.array(["Meet", "Raj", "Jay", "Aman", "Dev"])
marks = np.array([75, 90, 65, 85, 95])
# 1. Sort students by marks in ascending order.
indices = np.argsort(marks)
print(marks[indices])

# 2. Display their names and marks together.
indices = np.argsort(marks)[::-1]

print(names[indices])
print(marks[indices])

# 3. Display students in descending order (highest marks first).

scores = np.array([
    [70, 40, 90],
    [60, 80, 50]
])

# 1. Find sorted indices using axis=1.
indices = np.argsort(scores,axis=1)
print(indices)

# 2. Find sorted indices using axis=0.
indices = np.argsort(scores,axis=0)
print(indices)


#  1. np.argwhere()
# Definition: np.argwhere() is used to find the indices (positions) of elements that satisfy a given condition. It returns the indices as rows in a 2D array.

data = np.array([10, 20, 30, 40, 50])

print(np.argwhere(data > 25))

data = np.array([
    [10, 40, 30],
    [50, 20, 60]
])

print(np.argwhere(data > 30))

# 2. np.nonzero()
# Definition: np.nonzero() returns the indices of all elements that are not equal to zero.
data = np.array([0, 10, 0, 20, 30, 0])

print(np.nonzero(data))
#Explanation: Non-zero values are located at indices 1, 3 and 4.
data = np.array([
    [0, 10, 0],
    [20, 0, 30]
])

print(np.nonzero(data))

# Explanation: The non-zero elements are located at:
# - (0, 1) → 10
# - (1, 0) → 20
# - (1, 2) → 30

# Feature	                np.argwhere()	                        np.nonzero()
# Purpose	        Finds positions satisfying a condition	    Finds positions of non-zero elements

# Input	            Usually a condition	                        An array

# 1D output	        2D array of indices	                        Tuple containing an index array

# 2D output        	Row-column coordinates	                    Tuple of row and column index arrays

# - np.argwhere() → Find positions based on a condition.
# - np.nonzero() → Find positions of non-zero elements.

# np.take()
# Definition: np.take() is used to select elements from an array using their index positions. It works similarly to indexing but allows you to select multiple indices at once.

#np.take(array, indices, axis=None)
# - array: Original array.
# - indices: Index positions of elements to select.
# - axis: Axis along which elements are selected. Default is None (the array is flattened first).

data = np.array([10, 20, 30, 40, 50])

print(np.take(data, [0, 2, 4]))

#Explanation: Selects elements at indices 0, 2 and 4.

data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(np.take(data, [0, 2], axis=0))

#Explanation: Selects rows at index 0 and 2.

print(np.take(data, [0, 2], axis=1))
#Explanation: Selects columns at index 0 and 2.


#Example 4 — Negative indices
data = np.array([10, 20, 30, 40, 50])

print(np.take(data, [-1, -2]))
#Explanation: Negative indices select elements from the end.

# Difference between indexing and np.take()
# Indexing	                    np.take()
# data[0]	                    np.take(data, 0)
# data[[0,2]]	                np.take(data, [0,2])
# Supports slicing	            Selects specified indices

# Remember: np.take() is useful when you want to select multiple specific elements, rows or columns using their index positions.

# np.put() — Replacing elements at specific positions
# Definition: np.put() is used to replace values at specified index positions in an array. It modifies the original array directly.

data = np.array([10, 20, 30, 40, 50])

np.put(data, [1, 3], [200, 400])

print(data)

# Explanation:
# - Index 1: 20 is replaced with 200.
# - Index 3: 40 is replaced with 400.
# Important: Unlike np.take(), which selects values, np.put() modifies values at specified positions.

# 1. What is np.select()?
# np.select() is used to assign values based on multiple conditions in a NumPy array.

# It works similarly to Python's if-elif-else statements but allows us to process an entire array without writing a loop.

# Real-world applications:
# - Categorizing customers based on their spending.
# - Assigning grades based on student marks.
# - Categorizing products based on price.
# - Classifying sales performance.
# - Creating new categorical features for machine learning.

#np.select(conditions, choices, default=value)

# Parameter	                Description
# conditions	    List of Boolean conditions
# choices	        List of corresponding replacement values
# default	        Value assigned when no condition is satisfied

import numpy as np

marks = np.array([95, 82, 73, 65, 45, 30])

conditions = [
    marks >= 90,
    marks >= 80,
    marks >= 70,
    marks >= 60,
    marks >= 35
]

choices = ["A+", "A", "B", "C", "D"]

result = np.select(conditions, choices, default="Fail")

print(result)

# 5. Difference between np.where() and np.select()
# Feature	                        np.where()	            np.select()
# Conditions	                One condition per call	    Multiple conditions
# Similar to	                if-else	                    if-elif-else
# Vectorized	                Yes	                        Yes
# Original array modified	    No	                         No
# Best for	                    Simple decisions	        Multiple categories
#You can use nested np.where() for multiple conditions, but np.select() is generally easier to read.



#Do when you revisen start
prices = np.array([150, 500, 1200, 2500, 4500, 8000])

# Categorize products:
# Price >= 5000 : Premium
# Price >= 2000 : Expensive
# Price >= 1000 : Medium
# Otherwise    : Budget

performance = np.array([95, 78, 45, 88, 60, 32])

# Score >= 90 : Excellent
# Score >= 75 : Good
# Score >= 50 : Average
# Otherwise   : Poor