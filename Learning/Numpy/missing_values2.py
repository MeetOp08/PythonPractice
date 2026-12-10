import numpy as np

####np.nan_to_num() — Replacing missing values

# 1. What does np.nan_to_num() do?
# In real datasets, some numerical values may be missing (NaN).

#ex
# data = np.array([10, 20, np.nan, 40, 50])
# We can replace the missing value with zero:
# result = np.nan_to_num(data, nan=0)
# print(result)
# Output:
# [10. 20.  0. 40. 50.]


# Syntax:
# np.nan_to_num(array, nan=value)
# - array: The original NumPy array.
# - nan=value: The value that replaces every NaN.

# 2. Replace NaN with the mean
# Sometimes replacing missing values with zero is inappropriate. We can instead calculate the mean of available values.

# data = np.array([10, 20, np.nan, 40, 50])

# mean_value = np.nanmean(data)

# result = np.nan_to_num(data, nan=mean_value)

# print(mean_value)
# print(result)

#Important: Mean imputation is not always the best choice. For data with extreme values (outliers), median imputation may be more suitable.

# # Exercise 1
# temperatures = np.array([25, np.nan, 30, np.nan, 35])
# # Replace NaN values with 0.
# result = np.nan_to_num(temperatures,nan=0)
# print(result)


# # Exercise 2
# marks = np.array([70, 80, np.nan,90, 60])
# # Replace NaN values with 50.
# result = np.nan_to_num(marks,nan=50)
# print(result)


# # Exercise 3
# sales = np.array([100, np.nan, 300, 400, np.nan])
# # Replace NaN values with the mean of available sales.
# mean_value = np.nanmean(sales)
# result = np.nan_to_num(sales, nan=mean_value)
# print(result)



# Removing missing values
# In the previous lesson, we learned how to replace missing values using np.nan_to_num().
# Now we'll learn how to remove missing values completely.

# # 1. Why do we remove missing values?
# # Imagine we have student marks:
# marks = np.array([70, 80, np.nan, 90, 60])
# # Here, one student's marks are missing.
# # Sometimes, instead of filling that missing value with zero, the mean, or the median, we may decide to exclude it from our analysis.
# # Expected cleaned array:
# # [70. 80. 90. 60.]

# # 2. Understanding the code
# # Let's break this into three steps.

# # Step 1 — Identify missing values

# np.isnan(marks)#[False False  True False False]
# #True means the value is missing.

# #Step 2 — Reverse the Boolean results
# ~np.isnan(marks)#[ True  True False  True  True]
# # Now:
# # - True means the value is not missing.
# # - False means the value is missing.

# #Step 3 — Select only valid values
# clean_marks = marks[~np.isnan(marks)]
# print(clean_marks)#[70. 80. 90. 60.]


# # 3. Another useful method: np.isnan() with Boolean indexing
# # You can also store the Boolean mask in a variable:
# missing_mask = np.isnan(marks)
# clean_marks = marks[~missing_mask]
# # This is useful when you want to reuse the mask for multiple operations.

# # 4. Important: Removing vs replacing
# # Method	                        What happens
# # np.nan_to_num()	        Replaces missing values
# # data[~np.isnan(data)]	    Removes missing values
# # np.nanmean()	            Calculates mean while ignoring missing values

# # One important limitation: this filtering approach works well for a 1D array. For 2D datasets, we must decide whether to remove entire rows or columns, which we'll cover separately.

# # Exercise 1
# data = np.array([10, 20, np.nan, 40, 50, np.nan, 70])
# # Remove all NaN values.
# print(data[~np.isnan(data)])

# # Exercise 2
# marks = np.array([45, np.nan, 67, 89, np.nan, 76, 90])
# # 1. Create a Boolean mask for missing values.
# marks_nan = np.isnan(marks)
# print(data[~marks_nan])
# # 2. Create a clean array without missing values.
# print(marks[~np.isnan(marks)])
# # 3. Calculate the mean of the clean array.
# print(np.nanmean(marks))

# # Exercise 3
# sales = np.array([100, 200, np.nan, 400, 500, np.nan, 700])

# # 1. Remove missing values.
# print(sales[~np.isnan(sales)])
# # 2. Calculate the total sales.
# print(np.nansum(sales))
# # 3. Find the maximum sales value.
# print(np.nanmax(sales))


#####np.isinf() and np.isfinite()
# 1. What is infinity in NumPy?
# In NumPy, infinity is represented by:
# - np.inf — positive infinity.
# - -np.inf — negative infinity.
# - np.nan — missing or undefined numerical value.

data = np.array([10, 20, np.inf, 40, -np.inf, np.nan])
print(data)

#NumPy may produce infinite values when dividing non-zero numbers by zero. These values can cause problems in calculations and data analysis.

# 2. np.isinf() — Detect infinite values
# This function checks whether each element is positive or negative infinity.

# Syntax:np.isinf(array)

# data = np.array([10, 20, np.inf, 40, -np.inf, np.nan])
# print(np.isinf(data))

#np.isinf() detects infinity, not NaN.

# 3. np.isfinite() — Detect valid finite values
# This function checks whether a value is neither infinity nor NaN.

# Syntax:np.isfinite(array)

# data = np.array([10, 20, np.inf, 40, -np.inf, np.nan])
# print(np.isfinite(data))

#Important: Removing infinity is not always the final solution. You should investigate why it appeared. For example, it could indicate a division-by-zero problem in the original calculation.

# # Exercise 1
# data = np.array([10, np.inf, 30, -np.inf, np.nan, 50])

# # 1. Detect infinite values.
# print(np.isinf(data))
# # 2. Count the infinite values.
# print(np.sum(np.isinf(data)))
# # 3. Detect NaN values.
# print(np.isnan(data))


# # Exercise 2
# temperatures = np.array([25, 30, np.inf, 35, np.nan, 40])

# # 1. Identify finite values.
# print(np.isfinite(temperatures))
# # 2. Create a new array containing only finite values.
# finite_values = np.isfinite(temperatures)
# print(temperatures[finite_values])
# # 3. Calculate the mean of finite values.
# print(np.mean(temperatures[finite_values]))

# # Exercise 3
# sales = np.array([100, 200, np.inf, 400, np.nan, 600, -np.inf])

# # 1. Count infinite values.
# print(np.sum(np.isinf(sales)))
# # 2. Count NaN values.
# print(np.sum(np.isnan(sales)))
# # 3. Create a clean array containing only finite values.
# print(sales[np.isfinite(sales)])
# # 4. Calculate total sales of the clean array.
# print(np.sum(sales[np.isfinite(sales)]))
