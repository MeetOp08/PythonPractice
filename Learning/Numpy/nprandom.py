import numpy as np



# NumPy Random – Progress summary
# You've now learned these functions:
# Function              	    Purpose
# np.random.rand()	        Generate random decimal numbers
# np.random.randint()	    Generate random integers
# np.random.seed()	        Set a reproducible random sequence (legacy API)
# np.random.default_rng()	Create a modern random generator
# rng.integers()	        Generate random integers using the generator
# rng.choice()	            Randomly select elements
# rng.shuffle()	            Shuffle an array in place
# rng.permutation()	        Return a shuffled copy

# NumPy Random Number Generation (np.random)
# In NumPy, np.random is used to generate random numbers and random arrays.

# Random numbers are useful for:
# - Creating sample datasets.
# - Testing Python programs.
# - Simulating real-world situations.
# - Splitting data for machine learning experiments.
# - Initializing values in machine learning models.

###### np.random.rand()
# This function generates random decimal numbers between 0 and 1.

# numbers = np.random.rand(5)

# print(numbers)


# # Generate 5 random decimal numbers using np.random.rand().
# print(np.random.rand(5))

# # Generate 10 random integers between 1 and 50 (including 50).
# print(np.random.randint(1,51,size=10))

# # Generate a 2D array with 3 rows and 4 columns, containing random integers between 10 and 100 (including 100).
# print(np.random.randint(10,101,size=(3,4)))

# # For data = np.random.randint(1, 20, size=(4, 3)), explain what .shape, .ndim, and .size represent.
# #shape =(3,4) ,ndim =2,size = 12



######np.random.seed()

# What is np.random.seed()?
# It initializes the random number generator so that the same sequence of random values can be reproduced.

# np.random.seed(42)
# print(np.random.randint(1,10,size=5))#Run this code multiple times, and you will get the same output


# Why is this useful in Data Science?
# Suppose you are testing a machine learning model.

# You want to compare two models using the same randomly generated data.

# If your random data changes every time, your comparison may become inconsistent.

# Using a fixed seed helps make your experiments reproducible.


# np.random.seed(10)
# print(np.random.randint(1, 100, size=5))

# np.random.seed(10)#The second output will generally be different because seed 20 initializes a different random sequence
# print(np.random.randint(1, 100, size=5))


# Modern NumPy random generation
# There is a newer recommended approach using np.random.default_rng().

# np.random.seed(10)
# print(np.random.randint(1, 100, size=5))

# rng = np.random.default_rng(10)
# print(rng.integers(1, 100, size=5))

# rng = np.random.default_rng(42)

# a = rng.integers(1, 50, size=5)
# b = rng.integers(1, 50, size=5)

# print(a)
# print(b)


######## np.random.choice()
#Now let's learn how to randomly select values from an existing array.

# students = np.array(["Amit", "Rahul", "Priya", "Neha", "Karan"])
# rng = np.random.default_rng(42)
# student = rng.choice(students)
# print(student)

# selected = rng.choice(students, size=3)
# print(selected)



# # Exercise 1: Create an array containing numbers from 10 to 50 and randomly select one number using rng.choice().
# rng = np.random.default_rng(42)
# numbers = rng.integers(10,51,size = 10)
# selected = rng.choice(numbers)
# print(selected)

# # Exercise 2: Create an array of five student names and randomly select three students.

# students = np.array(["Amit", "Rahul", "Priya", "Neha", "Karan"])
# selected = np.random.choice(students,size=3)
# print(selected)

# # Exercise 3: What is the difference between these two?
# A. Without specifying replace
# rng.choice(students, size=3)



# By default, replace=True.

# This means selection happens with replacement.

# Example:
# ['Amit' 'Priya' 'Amit']


# Notice Amit appears twice. This is allowed.
# B. Using replace=False
# rng.choice(students, size=3, replace=False)



# This means selection happens without replacement.

# Example:
# ['Amit' 'Priya' 'Karan']


# No student can appear twice in the same selection.


# students = np.array(["Amit", "Rahul", "Priya", "Neha", "Karan"])
# selected = np.random.choice(students,size=3,raplace = False)
# print(selected)

# Question 1: Is this code valid?
# rng.choice(students, size=7, replace=False)
#no,without replace it is true,but with replace it is false because array contains 5 elements and we demand 7 with relpace = False so it is not possible

# Question 2: If you want to select 7 students from the same 5 students, allowing duplicates, which value should you use for replace?
#True or nothing cuz by default it is true

# Question 3: What is the default value of replace if you don't specify it?
#true


#####1. np.random.shuffle()
# It randomly rearranges the elements of an array in place

# rng = np.random.default_rng(42)
# marks = np.array([65, 80, 45, 90, 70])
# rng.shuffle(marks)
# print(marks)
#It means the original array itself gets modified.

# np.random.permutation()
# This also randomly rearranges elements, but it returns a new array and leaves the original unchanged.

# marks = np.array([65, 80, 45, 90, 70])
# shuffled_marks = rng.permutation(marks)
# print("Original:", marks)
# print("Shuffled:", shuffled_marks)

# # Exercise 1 – Shuffle
# data = np.array([10, 20, 30, 40, 50])
# # Shuffle the array using rng.shuffle().# Print the result.
# rng = np.random.default_rng(42)
# rng.shuffle(data)
# print(data)

# # Exercise 2 – Permutation
# data = np.array([10, 20, 30, 40, 50])# Use rng.permutation() and store the result in a new variable.
# # Print both original and shuffled arrays.
# result=rng.permutation(data)
# print(result)
# print(data)

# # Exercise 3 – Conceptual question
# # If you want to rearrange an array but preserve the original array, which function should you use?
# #rng.permutation

# # Exercise 4 – Important question
# # What will happen here?
# data = np.array([10, 20, 30, 40, 50])
# result = rng.shuffle(data)
# print(result)
# output : None



#Final practice – Mini Data Science exercise
marks = np.array([45, 67, 89, 34, 76, 90, 55, 81, 62, 73])

# Create a random generator with seed 100.
rng=np.random.default_rng(100)

# Randomly select 4 marks using rng.choice(), without replacement.
print(rng.choice(marks,size = 4,replace=False))

# Shuffle the original marks array using rng.shuffle().
original=marks.copy()
rng.shuffle(marks)
print(marks)

# Create a shuffled copy using rng.permutation() and store it in a new variable.
copydata=rng.permutation(marks)
print(copydata)

# Print the original and shuffled arrays to demonstrate whether the original changed.
print(original)
print(copydata)