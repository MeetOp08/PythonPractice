import numpy as np
#np.logical_and(), np.logical_or(), np.logical_not()


# 4. Quick comparison
# Function	                Meaning	Operator            equivalent
# np.logical_and(a, b)	    Both conditions True	    a & b
# np.logical_or(a, b)	    At least one True	        a \| b
# np.logical_not(a)     	Reverse True/False	        ~a

# 1. np.logical_and()
# Purpose: Checks whether two conditions are both True

# 1. np.logical_and(condition1, condition2)

marks = np.array([45, 67, 89, 34, 76, 90, 55, 81])
result = np.logical_and(marks >= 50, marks <= 80)
print(result)

## 2. np.logical_or()
#Checks whether at least one of the two conditions is True.

#np.logical_or(condition1, condition2)

marks = np.array([45, 67, 89, 34, 76, 90, 55, 81])
result = np.logical_or(marks < 40, marks > 85)
print(result)

# 3. np.logical_not()
#Purpose: Reverses a Boolean condition.

#np.logical_not(condition)

marks = np.array([45, 67, 89, 34, 76, 90])
result = np.logical_not(marks > 70)
print(result)