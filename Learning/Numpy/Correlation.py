import numpy as np

#Correlation is a very important concept in Data Science, Statistics and Machine Learning. First, we will understand the concept in simple language and then learn the NumPy function.

# 1. What is correlation?
# Correlation measures the strength and direction of the relationship between two variables.

# For example, suppose you are analyzing employee data and want to understand:
# - Does salary increase as experience increases?
# - Does performance improve as working hours increase?
# - Does bonus percentage increase as performance improves?
# Correlation helps us understand these relationships numerically.

# 2. Types of correlation

# 1) Positive correlation
# When one variable increases, the other tends to increase.
# Example: Experience and salary.

# 2) Negative correlation
# When one variable increases, the other tends to decrease.
# Example: Product price and demand.

# 3) Zero or near-zero correlation
# There is no clear linear relationship between the variables.
# Example: Shoe size and exam marks.

# Correlation coefficient range
# The Pearson correlation coefficient ranges from -1 to +1.

# Correlation	            Interpretation
# +1.0	                Perfect positive
# +0.8	                Strong positive
# +0.5	                Moderate positive
# +0.2	                Weak positive
# 0.0	                No linear correlation
# -0.2	                Weak negative
# -0.5	                Moderate negative
# -0.8	                Strong negative
# -1.0	                Perfect negative

#These strength categories are approximate guidelines, not universal rules.

# What is np.corrcoef()?
# np.corrcoef() calculates the Pearson correlation coefficients between numerical variables.

#np.corrcoef(x, y)


Experience = np.array([1, 2, 3, 4, 5])
Salary = np.array([20000, 30000, 40000, 50000, 60000])

print(np.corrcoef(Experience, Salary))

# [[1. 1.]
#  [1. 1.]]

# But why does it return four values instead of one?
# np.corrcoef() returns a correlation matrix.


# 
# Experience    [[1. 1.]
# Salary        [1. 1.]]
# 

#Grey: Variable compared with itself.Green: Experience compared with salary.

# Index	Meaning
# [0,0]	Experience vs Experience
# [0,1]	Experience vs Salary
# [1,0]	Salary vs Experience
# [1,1]	Salary vs Salary

# Can we use [1, 0] instead?
# Yes! Both return the same correlation.
# print(np.round(result[0, 1], 2))
# # 0.85

# print(np.round(result[1, 0], 2))
# # 0.85


# A nonconstant variable has a perfect correlation of 1 with itself.

# To retrieve only the correlation between experience and salary:

result = np.corrcoef(Experience, Salary)
print(result[0, 1])
# 1.0

# Example 2 — Negative correlation

Price = np.array([100, 200, 300, 400, 500])
Demand = np.array([50, 40, 30, 20, 10])

print(np.corrcoef(Price, Demand))
# [[ 1. -1.]
#  [-1.  1.]]

print(np.corrcoef(Price, Demand)[0, 1])
# -1.0

#This means that as price increases, demand decreases in a perfectly linear relationship in this example.

#Correlation between multiple variables
#We can also calculate correlations between more than two variables.

Experience = np.array([1, 2, 3, 4, 5])
Salary = np.array([20000, 30000, 40000, 50000, 60000])
Performance = np.array([5, 7, 6, 8, 9])
result = np.corrcoef([Experience, Salary, Performance])
print(np.round(result, 2))

# [[1.  1.  0.9]
#  [1.  1.  0.9]
#  [0.9 0.9 1. ]]

#  Important things to remember
# - Correlation does not mean causation. Two variables may be related without one causing the other.
# - Zero Pearson correlation does not necessarily mean there is no relationship. There could be a nonlinear relationship.
# - Outliers can significantly affect correlation.
# - Missing values can produce NaN results.
# - A constant variable has undefined Pearson correlation because its standard deviation is zero.

# Exercise 1 — Experience and salary

Experience = np.array([1, 3, 5, 7, 9])
Salary = np.array([25000, 35000, 45000, 55000, 65000])

# 1. Calculate the correlation matrix.
result = np.corrcoef(Experience,Salary)
print(result)

# 2. Extract the correlation coefficient.
print(result[0,1])

# 3. Identify the type of correlation.
#Positive correlation


# Exercise 2 — Price and sales

Price = np.array([100, 200, 300, 400, 500])
Sales = np.array([90, 70, 60, 40, 20])

# 1. Calculate the correlation coefficient.
result = np.corrcoef(Price,Sales)[0,1]
print(result)

# 2. Round the result to 2 decimal places.
print(np.round(result,2))

# 3. Identify the type of correlation.
#Negative Correlation

# Exercise 3 — Employee dataset
# 1. Find the correlation between Experience and Salary.

# 2. Find the correlation between PerformanceScore
#    and BonusPercentage.

# 3. Find the correlation between WorkingHours
#    and PerformanceScore.

# 4. Round all results to 2 decimal places.

# 5. Identify which pair has the strongest correlation
#    (compare absolute correlation values).


# result = np.corrcoef([
#     data["Experience"],
#     data["Salary"],
#     data["PerformanceScore"]
# ])

# # Experience vs Salary
# result[0, 1]

# # Experience vs PerformanceScore
# result[0, 2]

# # Salary vs PerformanceScore
# result[1, 2]

