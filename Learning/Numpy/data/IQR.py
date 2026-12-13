import numpy as np

# This is one of the important statistical concepts in Data Science. We use it during data cleaning, exploratory data analysis (EDA) and Machine Learning.
# 1. What is an outlier?
# An outlier is a value that is unusually different from the other observations in a dataset.

# For example:
# salary = np.array([25000, 28000, 30000, 32000, 35000, 150000])
# Here, ₹150,000 is unusually high compared with the other salaries.

#Outliers can occur because of incorrect data entry, measurement errors, unusual events or genuine extreme observations.


# 2. What is IQR?
# IQR stands for Interquartile Range. It measures the spread of the middle 50% of the data.

# You have already learned np.percentile(), so understanding IQR should be relatively easy.
# Quartil     Percentile	    Meaning
# Q1            25th	    First quartile
# Q2	        50th	    Median
# Q3	        75th	    Third quartile

# Formula:
# IQR=Q3-Q1

# 3. Formulas for outlier detection
# We calculate two boundaries using the IQR.

# Lower bound:
# LowerBound=Q1 - 1.5 * IQR


# Upper bound:
# UpperBound=Q3 + 1.5 * IQR

# Any value below the lower bound or above the upper bound is flagged as a potential outlier.
# The multiplier 1.5 is a commonly used statistical convention, not a compulsory rule for every dataset.

# Outlier:
# A value that is unusually different from most other
# values in a dataset.

# IQR (Interquartile Range):
# Measures the spread of the middle 50% of the data.

# Q1:
# The 25th percentile of the data.

# Q3:
# The 75th percentile of the data.

# Lower Bound:
# The boundary below which values are flagged as outliers.

# Upper Bound:
# The boundary above which values are flagged as outliers.

# Purpose of IQR:
# To measure data spread and identify potential outliers
# without being heavily influenced by extreme values.

data = np.array([10, 20, 30, 40, 50, 60, 200])
#Step 1 — Calculate Q1 and Q3

Q1, Q3 = np.percentile(data, [25, 75])
print(Q1)
# 25.0
print(Q3)
# 55.0

#Step 2 — Calculate IQR
IQR = Q3 - Q1
print(IQR)
# 30.0

#Step 3 — Calculate boundaries
LowerBound = Q1 - 1.5 * IQR
UpperBound = Q3 + 1.5 * IQR

print(LowerBound)
# -20.0

print(UpperBound)
# 100.0

#Step 4 — Detect outliers
outliers = data[(data < LowerBound) | (data > UpperBound)]

print(outliers)
# [200]