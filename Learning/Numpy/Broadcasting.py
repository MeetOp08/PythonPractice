import numpy as np

# Broadcasting is one of the most important concepts in NumPy. It allows us to perform arithmetic operations between arrays of different shapes without manually changing their dimensions.

# Let's understand it from the basics.
# 1. What is broadcasting?
# Broadcasting means NumPy automatically adjusts how arrays interact during an operation so that compatible shapes can work together.


# our first broadcasting exercises
# Let's start with simple exercises. Don't worry about complicated shapes yet.

# Exercise 1 – Array and scalar

data = np.array([10, 20, 30, 40, 50])

# Add 10 to every element using broadcasting.
print(data+10)

# Exercise 2 – Array and scalar multiplication
prices = np.array([100, 200, 300, 400])
print(prices*2)

# Exercise 3 – Two arrays with the same shape
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])
#Add both arrays.
print(a+b)

#Exercise 4 – Broadcasting with a 2D array
sales = np.array([
    [100, 200, 300],
    [150, 250, 350]
])

increase = np.array([10, 20, 30])

#Add increase to every row of sales.
print(sales+increase)
#if you want to know about more then go and see in chatgpt python leanrning roadmap 5.
