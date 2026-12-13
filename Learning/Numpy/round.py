import numpy as np

# 1. What is np.round()?
# np.round() is used to round numerical values to a specified number of decimal places.

# In Data Science, we use it to make calculated results more readable, especially when working with financial data, statistical calculations, percentages and reports.
# np.round(array, decimals=0)
# Parameter	        Description
# array	Input   numerical array
# decimals=0	Round to the nearest integer value
# decimals=1	Keep one decimal place
# decimals=2	Keep two decimal places
# decimals=-1	Round to the nearest ten
# decimals=-2	Round to the nearest hundred


# data = np.array([12.3456, 45.6789, 78.9123])

# print(np.round(data))
# # [12. 46. 79.]

# print(np.round(data, 1))
# # [12.3 45.7 78.9]

# print(np.round(data, 2))
# # [12.35 45.68 78.91]

# print(np.round(data, 3))
# # [12.346 45.679 78.912]

# data = np.array([1234, 5678, 9876])

# # Round to nearest 10
# print(np.round(data, -1))
# # [1230 5680 9880]

# # Round to nearest 100
# print(np.round(data, -2))
# # [1200 5700 9900]

# # Round to nearest 1000
# print(np.round(data, -3))
# # [1000 6000 10000]

# data = np.array([1.5, 2.5, 3.5, 4.5, 5.5, 6.5])

# print(np.round(data))
# # # [2. 2. 4. 4. 6. 6.]
# # Instead of always rounding .5 upwards, NumPy rounds exact halfway values towards the nearest even number. Floating-point precision can also affect rounding results.

# # Average salary rounded to 2 decimal places.
# print(np.round(np.mean(data["Salary"]), 2))

# # Standard deviation rounded to 2 decimal places.
# print(np.round(np.std(data["Salary"]), 2))

# # Annual bonus rounded to 2 decimal places.
# AnnualSalary = data["Salary"] * 12

# AnnualBonus = AnnualSalary * data["BonusPercentage"] / 100

# print(np.round(AnnualBonus, 2))
# Important: np.round() returns rounded numerical values, not formatted strings. It does not modify the original array by default.
# Exercise 1
prices = np.array([125.4567, 450.7892, 789.1234, 999.9999])

# Round all prices to 2 decimal places.
print(np.round(prices,2))


# Exercise 2
salaries = np.array([32456, 45678, 67891, 89456])

# Round all salaries to the nearest 1000.
print(np.round(salaries,-3))

# Exercise 3 — Employee dataset
# Calculate the average performance score of IT employees
# and round the result to 2 decimal places.

data = np.genfromtxt(

    "data/employees.csv",
    delimiter = ",",
    names=True,
    dtype=None,
    encoding = "utf-8"
)
index = data["Department"] == 'IT'  

PerformanceScore = np.mean(data["PerformanceScore"][index])
print(np.round(PerformanceScore,2))

