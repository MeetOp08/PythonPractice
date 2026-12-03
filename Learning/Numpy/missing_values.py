import numpy as np

# Missing Values (np.nan, np.isnan(), np.nanmean())
# In real-world Data Science projects, datasets are not always complete. Sometimes values are missing because a customer didn't provide information, a sensor failed, or data wasn't recorded.

# We need to identify and handle these missing values before analysing the data.

# 1. What is np.nan?
# NaN means Not a Number.

# NumPy uses np.nan to represent a missing or und



# data = np.array([10, 20, np.nan, 40, 50])

# print(data)#Notice that NumPy has converted the integer values into floating-point values.Because np.nan is a floating-point value, and a NumPy array normally has one common data type
# #[10. 20. nan 40. 50.]

# # 2. Problem with np.nan

# print(np.sum(data))  # nan
# print(np.min(data))  # nan
# print(np.max(data))  # nan

# # 3. What is  np.isnan()?
# # np.isnan() checks whether each value is NaN.

# # It returns a Boolean array:
# # - True means the value is NaN.
# # - False means the value is not NaN.


# data = np.array([10, 20, np.nan, 40, 50])

# print(np.isnan(data))#[False False True False False]
# #Count missing values
# #Remember that True behaves like 1 and False behaves like 0.

# print(np.sum(np.isnan(data)))#1
# #This tells us that our dataset contains one missing value.

# # Find values that are not missing
# # You can use the opposite condition:

# print(data[~np.isnan(data)])#[10. 20. 40. 50.]

# # Here:
# # - np.isnan(data) identifies missing values.
# # - ~np.isnan(data) identifies non-missing values.
# # - Boolean indexing filters the array.

# # 4. What is np.nanmean()?
# # np.nanmean() calculates the mean while ignoring NaN values.

# data = np.array([10, 20, np.nan, 40, 50])

# print(np.nanmean(data))

# # Normal function	    NaN-aware function
# # np.sum()	                np.nansum()
# # np.mean()                 np.nanmean()
# # np.min()	                np.nanmin()
# # np.max()	                np.nanmax()
# # np.std()	                np.nanstd()
# # np.var()	                np.nanvar()
# # np.median()	            np.nanmedian()

marks = np.array([75, 80, np.nan, 65, 90])

# # Count missing values
# print(np.sum(np.isnan(marks)))

# # Calculate mean ignoring missing values
# print(np.nanmean(marks))

# # Find students with available marks
# print(marks[~np.isnan(marks)])



# Exercise 1
data = np.array([10, 20, np.nan, 40, np.nan, 60])

# 1. Check which values are NaN.
print(np.isnan(data))
# 2. Count the missing values.
print(np.sum(np.isnan(data)))


# Exercise 2
marks = np.array([45, 67, np.nan, 89, 76, np.nan, 90])

# 1. Calculate the mean using np.mean().
print(np.mean(marks))
# 2. Calculate the mean using np.nanmean().
print(np.nanmean(marks))
# 3. Explain the difference.
#np.mean gives nan and np.nanmean gives non nan values mean

# Exercise 3
sales = np.array([100, 200, np.nan, 400, 500, np.nan])

# 1. Find all non-missing values.
print(sales[~np.isnan(sales)])
# 2. Calculate the sum ignoring NaN.
print(np.nansum(sales))
# 3. Calculate the maximum ignoring NaN.
print(np.nanmax(sales))

# Exercise 4
temperatures = np.array([25, np.nan, 30, 35, np.nan, 40])

# 1. Count missing values.
print(np.sum(np.isnan(temperatures)))
# 2. Calculate the median ignoring missing values.
print(np.nanmedian(temperatures))
# 3. Calculate the standard deviation ignoring missing values.
print(np.nanstd(temperatures))

