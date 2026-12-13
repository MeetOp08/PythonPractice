import numpy as np

# Task 1: Load the CSV file.
data = np.genfromtxt(
    "data/employees.csv",
    delimiter=',',
    names=True,
    dtype=None,
    encoding='utf-8'
)

# Task 2: Print shape, size, ndim and dtype.
print(np.shape(data))
print(np.size(data))
print(np.ndim(data))
#print(np.dtype(data))

# Task 3: Display all column names.
print(data.dtype.names)

# Task 4: Display the first 5 employee records.
print(data[:5]) 

# Task 5: Calculate the average employee salary.
print(np.mean([data['Salary']]))

# Task 6: Find the total monthly salary of all employees.
print(np.sum(data['Salary']))


# Task 7: Find all unique departments.
print(np.unique(data["Department"]))

# Task 8: Count the number of employees in each department.
departments, counts = np.unique(
    data["Department"],
    return_counts=True
)

for department, count in zip(departments, counts):
    print(department, ":", count)

# Verify the total number of employees.
print(np.sum(counts))

# Task 10: Find the names of employees
# working in the IT department.
index = np.argwhere(data['Department'] == "IT")
print(data['Name'][index])

# Task 11: Find the name of the
# highest-paid employee.

index = np.argmax(data['Salary'])
print(data['Name'][index])


# Task 12: Find the name of the employee
# with the lowest performance score.
index = np.argmin(data['PerformanceScore'])
print(data['Name'][index])

# Task 13: Find the names of employees with
# more than 5 years of experience AND
# a salary greater than 40000.
index = np.logical_and(data['Experience']>5,data['Salary']>40000)
print(data['Name'][index])

# Task 14: Find the average salary of
# employees working in the IT department.
index = np.argwhere(data['Department'] == 'IT')
AvgSalary = np.mean(data['Salary'][index])
print(AvgSalary)

# Task 15: Calculate the total monthly salary
# of employees whose performance score is above 8.
index = np.argwhere(data['PerformanceScore']>8)
print(np.sum(data['Salary'][index]))

# Task 16: Find the names of the top 5
# highest-paid employees.
index = np.argsort(data['Salary'])[::-1]

print(data['Name'][index][:5])

# Task 17: Find the names of the bottom 5
# employees based on performance score.
index = np.argsort(data['PerformanceScore'])
print(data['Name'][index][:5])

# Task 18: Calculate the annual salary of each employee.
# AnnualSalary = Salary * 12
annualSalary = data['Salary']*12
print(annualSalary)

# Task 19: Calculate the annual bonus of each employee.
# Bonus = AnnualSalary * BonusPercentage / 100
print((data['Salary']*data['BonusPercentage'])/100)


# Exercise 1:
# Find the names of the top 3 most experienced employees.
index = np.argsort(data['Experience'])[::-1]
print(data['Name'][index][:3])

# Exercise 2:
# Find the names of the bottom 3 lowest-paid employees.
index= np.argsort(data['Salary'])
print(data['Name'][index][:3])

# Exercise 3:
# Calculate the total annual bonus of all employees.

AnnualSalary = data['Salary']*12
AnnualBonus = (AnnualSalary *data['BonusPercentage'])/100
print(AnnualBonus)

# Exercise 4:
# Calculate the total annual compensation of each employee.
# TotalCompensation = AnnualSalary + AnnualBonus

TotalCompensation = AnnualSalary+AnnualBonus
print(TotalCompensation)

# Task 20: Categorize employees using np.select().
# PerformanceScore >= 9 : Excellent
# PerformanceScore >= 7 : Good
# PerformanceScore >= 5 : Average
# Otherwise             : Poor
PerformanceScore = data['PerformanceScore']
conditions = [

    PerformanceScore >= 9,
    PerformanceScore >= 7,
    PerformanceScore >= 5
]
choices = ["Excellent","Good","Average"]
print(np.select(conditions,choices,default="Poor"))



# Task 21: Calculate the median, variance
# and standard deviation of salary.
print("Median:",np.median(data['Salary']))
print("variance:",np.var(data['Salary']))
print("Standard deviation:",np.std(data['Salary']))

# Task 22: Calculate the 25th, 50th and
# 75th percentiles of salary.
print(np.percentile(data['Salary'],25))
print(np.percentile(data['Salary'],50))
print(np.percentile(data['Salary'],75))


# Task 23: Find the names of the top 5
# highest-paid employees who work in
# the IT department.
ITEmployees = data[data['Department'] == 'IT']
index = np.argsort(ITEmployees['Salary'])[::-1][:5]
print(ITEmployees['Name'][index])

