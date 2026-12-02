import numpy as np
#np.logical_and(), np.logical_or(), np.logical_not()


# 4. Quick comparison
# Function	                Meaning	Operator            equivalent
# np.logical_and(a, b)	    Both conditions True	    a & b
# np.logical_or(a, b)	    At least one True	        a \| b
# np.logical_not(a)     	Reverse True/False	        ~a

# 1. np.logical_and()
# Purpose: Checks whether two conditions are both True

# # 1. np.logical_and(condition1, condition2)

# marks = np.array([45, 67, 89, 34, 76, 90, 55, 81])
# result = np.logical_and(marks >= 50, marks <= 80)
# print(result)

# ## 2. np.logical_or()
# #Checks whether at least one of the two conditions is True.

# #np.logical_or(condition1, condition2)

# marks = np.array([45, 67, 89, 34, 76, 90, 55, 81])
# result = np.logical_or(marks < 40, marks > 85)
# print(result)

# # 3. np.logical_not()
# #Purpose: Reverses a Boolean condition.

# #np.logical_not(condition)

# marks = np.array([45, 67, 89, 34, 76, 90])
# result = np.logical_not(marks > 70)
# print(result)


# marks = np.array([45, 67, 89, 34, 76, 90, 55, 81, 62, 73])

# # Exercise 1 — Logical AND
# # Find marks that are greater than or equal to 60 AND less than 80.
# print(np.logical_and(marks>=60,marks<81))

# # Exercise 2 — Logical OR
# # Find marks that are below 50 OR greater than 85.
# print(np.logical_or(marks<50,marks>85))

# # Exercise 3 — Logical NOT
# # Find marks that are NOT greater than 70.
# print(np.logical_not(marks>70))

# # Exercise 4 — Practical filtering
# # Extract the actual marks that satisfy both conditions:
# # - Greater than 40.
# # - Less than 90.
# # Use np.logical_and() with Boolean indexing.

# print(marks[np.logical_and(marks>40,marks<90)]) 



# These two functions help us check conditions across an entire NumPy array.
# The easiest way to understand them is:
# - np.any() asks: Is at least one condition True?
# - np.all() asks: Are all conditions True?


# Function	                                            Question	                            Returns True when
# np.any()	                                        Is at least one condition True?	    One or more elements are True
# np.all()	                                        Are all conditions True?	        Every element is True


# marks = np.array([45, 67, 89, 34, 76, 90, 55])


# result = np.any(marks>70)
# print(result)

# result = np.any(marks<10)
# print(result)

# result = np.all(marks>70)
# print(result)

# result = np.all(marks>30)
# print(result)



# marks = np.array([
#     [45, 67, 89],
#     [34, 76, 90],
#     [55, 81, 62]
# ])

# result = np.any(marks>50,axis=0)
# print(result)

# result = np.any(marks>50,axis=1)
# print(result)

# result = np.all(marks>50,axis=0)
# print(result)

# result = np.all(marks>50,axis=1)
# print(result)


marks = np.array([45, 67, 89, 34, 76, 90, 55, 81, 62, 73])

# Exercise 1 — np.any()
# Check whether at least one student scored more than 95.
print(np.any(marks>95))

# Exercise 2 — np.all()
# Check whether all students scored more than 30.
print(np.all(marks>30))

# Exercise 3 — np.any()
# Check whether at least one student scored below 40.
print(np.any(marks<40))

# Exercise 4 — np.all()
# Check whether all students scored less than 100.
print(np.all(marks<100))

# Exercise 5 — 2D array
# Use this dataset:
# scores = np.array([ 
                    # 45, 67, 89],    
                    # [34, 76, 90],    
                    # [55, 81, 62]
                    #])



# Find:
# 1. Whether each student scored at least 50 in one or more subjects. Use np.any() and axis=1.
print(np.any(marks>=50,axis = 1))

# 2. Whether each student scored at least 50 in all subjects. Use np.all() and axis=1.
print(np.all(marks>=50,axis = 1))




