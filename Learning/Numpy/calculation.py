import numpy as np

#np.cumsum() and np.cumprod()
#These functions are useful for calculating running totals and running products.

sales = np.array([100, 200, 150, 300])

# - np.cumsum() calculates the cumulative sum (running total).
# - np.cumprod() calculates the cumulative product (running multiplication).

#print(np.cumsum(sales))  [100 300 450 750]
# It calculates:
# - First: 100
# - Second: 100 + 200 = 300
# - Third: 100 + 200 + 150 = 450
# - Fourth: 100 + 200 + 150 + 300 = 750


# 1. np.cumsum() — Cumulative sum
# np.cumsum() calculates the running total of array elements.

# np.sum() gives one final total.
# np.cumsum() gives the running total at every position.
result = np.cumsum(sales)
print(result)

# 2. np.cumprod() — Cumulative product
# np.cumprod() calculates the running product (multiplication) of array elements.

numbers = np.array([2, 3, 4, 5])
result = np.cumprod(numbers)
print(result)


sales = np.array([
    [100, 200, 300],
    [150, 250, 350],
    [200, 300, 400]
])

print(np.cumsum(sales, axis=0))
print(np.cumsum(sales, axis=1))


# Exercise 1 — Basic cumulative sum
data = np.array([10, 20, 30, 40, 50])
# Find the cumulative sum using np.cumsum().
print(np.cumsum(data))

# Exercise 2 — Basic cumulative product
# Find the cumulative product using np.cumprod()
numbers = np.array([2, 3, 4, 5])
print(np.cumprod(numbers))

# Exercise 3 — Sales analysis
sales = np.array([500, 700, 400, 900, 600])
# Find:
# 1. Total sales using np.sum().
print(np.sum(sales))

# 2. Running sales total using np.cumsum().
print(np.cumsum(sales))

# Exercise 4 — 2D cumulative sum
data = np.array([ 
                  [10, 20, 30],   
                  [40, 50, 60],   
                  [70, 80, 90]
                 ])

# Find:
# 1. Cumulative sum with axis=0.
print(np.cumsum(data,axis=0))

# 2. Cumulative sum with axis=1.
print(np.cumsum(data,axis = 1))

# Exercise 5 — Understanding the difference
# Consider:
data = np.array([2, 4, 6])
# What will be the output of:
# print(np.cumsum(data)) 
#[2,6,12]

# print(np.cumprod(data))
#[2,8,48]

# Explain why the two outputs are different.
#because cumsum doing sum and cumprod doing multiplication

# p.diff() — Difference between consecutive elements
# 1. What is np.diff()?
# np.diff() calculates the difference between consecutive elements in an array.

#np.diff(array, n=1, axis=-1)

# array: Your input array.
# n: Number of times to calculate differences. Default is 1.
# axis: The axis along which differences are calculated.

data = np.array([10, 20, 35, 50, 80])
print(np.diff(data))#[10 15 15 30]

# Calculations:
# 20 − 10 = 10
# 35 − 20 = 15
# 50 − 35 = 15
# 80 − 50 = 30

# Notice that the original array contains 5 elements, but the result contains only 4.
# Why?
# Because np.diff() calculates differences between pairs of consecutive elements. Five elements produce four consecutive pairs.

#print(np.diff(data, n=2))

# First, NumPy calculates the first differences:
# [10 20 30 40]

# Then it calculates the differences of those results:
# 20 − 10 = 10
# 30 − 20 = 10
# 40 − 30 = 10
# So the second difference is:
# [10 10 10]


# sales = np.array([
#     [100, 200, 300],
#     [150, 250, 350],
#     [180, 280, 400]
# ])

# print(np.diff(sales, axis=0))

# print(np.diff(sales, axis=1))

# Exercise 1 — Basic difference
data = np.array([10, 25, 40, 35, 60])
# Calculate the differences using np.diff().
print(np.diff(data))

# Exercise 2 — Sales analysis
# sales = np.array([500, 700, 650, 900, 1000])

# Find:
# 1. The difference between consecutive sales values.
print(np.diff(sales))
# 2. Identify which periods experienced a decrease.
#2nd perioud(1 index values)

# Exercise 3 — Second difference
numbers = np.array([5, 10, 20, 35, 55])

# Calculate:
# 1. First difference using n=1.
print(np.diff(numbers,n=1))
# 2. Second difference using n=2.
print(np.diff(numbers,n=2))


# Exercise 4 — 2D array
data = np.array([   
 [10, 20, 30],    
 [40, 60, 80],   
 [70, 90, 120]])

# Find:
# 1. Differences using axis=0.
print(np.diff(data,axis=0))
# 2. Differences using axis=1.
print(np.diff(data,axis=1))


# Exercise 5 — Conceptual question
# If an array contains 8 elements, how many elements will the output contain when we use:
# 1. np.diff(data, n=1)?
7
# 2. np.diff(data, n=2)?
6
# 3. np.diff(data, n=3)?
5
# Explain why.

# because every itmw it take difference of it's first differences