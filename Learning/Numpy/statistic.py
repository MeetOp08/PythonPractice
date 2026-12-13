import numpy as np


# # ######1. np.mean() — average (quick revision).
# # Amarks=[48, 49, 50, 51, 52]
# # Bmarks=[10, 30, 50, 70, 90]

# # print(np.mean(Amarks))
# # print(np.mean(Bmarks))


# # Both have an average of 50, but their marks are distributed very differently.

# # Variance and standard deviation help us measure how spread out the values are around the average.

# #####Variance (np.var()) and Standard Deviation (np.std())


# # 2. What is variance?
# # Variance measures how far the data values are spread out from their mean (average).

# data = np.array([2, 4, 6])
# print(np.var(data))


# # Step 1 — Calculate the mean

# # Mean =2+4+6/3=4


# # Step 2 — Calculate the difference from the mean
# #Value	Difference from mean
# # 2     	    2 − 4 = -2
# # 4	        4 − 4 = 0
# # 6	        6 − 4 = 2 

# # Step 3 — Square each difference

# # We square them so that negative and positive differences don't cancel each other out.
# # Difference	Squared difference
# # -2	                    4
# # 0	                    0
# # 2	                    4

# # Step 4 — Calculate their average

# # Variance=4+0+4/3=2.67



# ######3. What is standard deviation?
# # Standard deviation tells us how spread out the values are, just like variance.

# # The difference is that standard deviation is the square root of variance.
# # Standard Deviation=sqrt of Variance

# print(np.std(data))

# # Variance: Measures spread using squared differences.
# # Standard deviation: Measures spread in the same units as the original data, making it easier to interpret.

# class_A = np.array([48, 49, 50, 51, 52])
# class_B = np.array([10, 30, 50, 70, 90])

# print("Classs A Mean:",np.mean(class_A))
# print("Classs B Mean:",np.mean(class_B))

# print("Class A variance:", np.var(class_A))
# print("Class B variance:", np.var(class_B))

# print("Class A std:", np.std(class_A))
# print("Class B std:", np.std(class_B))

# # Class A variance: 2.0
# # Class B variance: 800.0

# # Classs A Mean: 50.0
# # Classs B Mean: 50.0

# # Class A std: 1.4142135623730951
# # Class B std: 28.284271247461902

# #Notice that both classes have the same mean, but Class B has a much higher variance and standard deviation.


# ####5. Population vs sample — understanding ddof

# # NumPy calculates population variance and population standard deviation. It divides by the total number of values, N.
# # But sometimes we only have a sample of a larger population. In that case, we commonly use ddof=1, which divides by N-1.

# data = np.array([2, 4, 6])

# print(np.var(data))          # Population variance
# print(np.var(data, ddof=1))  # Sample variance

# print(np.std(data))          # Population std
# print(np.std(data, ddof=1))  # Sample std

# # 2.6666666666666665
# # 4.0

# # 1.632993161855452
# # 2.0

# When you have the complete population, divide the sum of squared differences by the total number of values, (N).
# \sigma^2 = \sum (x_i-\mu)^2/N

# When you have only a sample and want to estimate the population variance, divide by (n-1), rather than (n).
# s^2 = \sum (x_i-\bar{x})^2/n-1

# (N) = number of population values.
# (n) = number of sample values.
# (\mu\) = population mean.
# (\bar{x}\) = sample mean.


# Population standard deviation:
# \sigma = \sqrt{\sigma^2}

# Sample standard deviation:
# s = \sqrt{s^2}


# Type	                        VariancE                         Standard deviation
# Population	                    2.67	                            1.63
# Sample	                        4.00	                            2.00

# Notice that sample standard deviation is larger in this example because sample variance uses the smaller divisor \(n-1\).

# Exercise 1
data = np.array([10, 20, 30, 40, 50])

# 1. Calculate variance.
print(np.var(data))
# 2. Calculate standard deviation.
print(np.std(data))

# Exercise 2
marks = np.array([45, 55, 65, 75, 85])

# 1. Calculate mean.
print(np.mean(marks))
# 2. Calculate variance.
print(np.var(marks))
# 3. Calculate standard deviation.
print(np.std(marks))

# Exercise 3
numbers = np.array([2, 4, 6])

# 1. Calculate population variance.
print(np.var(numbers))
# 2. Calculate sample variance using ddof=1.
print(np.var(numbers,ddof = 1))

# Exercise 4
class_A = np.array([48, 49, 50, 51, 52])
class_B = np.array([10, 30, 50, 70, 90])

# Which class has greater standard deviation?
#second class has

# Write code to prove your answer.
print(np.std(class_A,ddof=1))
print(np.std(class_B,ddof=1))

#####np.median() and np.percentile()

# These functions help us understand the distribution of data. They are especially useful when analysing salaries, marks, house prices, customer spending, and other real-world datasets.
# 1. What is median?
# The median is the middle value when data is arranged in ascending order.

# data = np.array([10, 20, 30, 40])
# print(np.median(data))

# There are two middle values: 20 and 30.

# Median is their average:
# {20+30}/{2}=25
# Important: NumPy calculates the median even if your data has an even number of values.

# 2. What is percentile?
# A percentile tells us the value below which a specified percentage of observations falls.

# marks = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])

# print(np.percentile(marks, 25))
# print(np.percentile(marks, 50))
# print(np.percentile(marks, 75))



# Exercise 1
data = np.array([15, 25, 35, 45, 55])

# 1. Find the median.
print(np.median(data))

# Exercise 2
numbers = np.array([10, 20, 30, 40, 50, 60])

# 1. Find the median.
print(np.median(numbers))
# 2. Explain why the result is not one of the original values.
#there are two values at the middle so it takes avg of that.


# Exercise 3
salary = np.array([20000, 22000, 24000, 26000, 200000])

# 1. Calculate mean.
print(np.mean(salary))
# 2. Calculate median.
print(np.median(salary))
# 3. Which one better represents the typical salary here? Why?
#the mean value's salary represents typical.

# Exercise 4
marks = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])

# Calculate:
# 1. 25th percentile.
print(np.percentile(marks,25))
# 2. 50th percentile.
print(np.percentile(marks,50))
# 3. 75th percentile.
print(np.percentile(marks,75))
# 4. 90th percentile.
print(np.percentile(marks,100))


# Exercise 5
# Calculate 25th, 50th, and 75th percentiles
# together using one np.percentile() call.
print(np.percentile(marks,[25,50,75]))

