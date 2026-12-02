import numpy as np

# 1. What is np.clip()?
# np.clip() is used to restrict array values within a specified minimum and maximum range.

# In simple words:
# - Values below the minimum are replaced with the minimum.
# - Values above the maximum are replaced with the maximum.
# - Values already within the range remain unchanged.

data = np.array([-20, 10, 25, 40, 55, 75, 100, 130])

# Exercise 1 — Basic clipping
# Restrict all values between 0 and 100.
result = np.clip(data,0,100)
print(result)

# Exercise 2 — Change the range
# Restrict all values between 20 and 80.
result = np.clip(data,20,80)
print(result)

# Exercise 3 — Understand original data
# Apply np.clip() to restrict values between 10 and 90.
result = np.clip(data,10,90)
# Print both:
# 1. The clipped result.
print(result)
# 2. The original data array.
print(data)
# Check whether the original array changes.
#No changes in origina array


# Exercise 4 — Practical challenge
# Consider this student marks dataset:
marks = np.array([45, 67, 89, 105, -5, 76, 120, 34])
# Assume valid marks must be between 0 and 100.
# Use np.clip() to correct values outside this range.
result =np.clip(marks,0,100)


# Exercise 5 — Conceptual question
# What is the difference between these two statements?
result = np.clip(data, 0, 100)#store changes in variable so original array will not change
data = np.clip(data, 0, 100)#store changes in original array so original array will change
