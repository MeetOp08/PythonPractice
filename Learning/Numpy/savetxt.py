# 1. What is np.savetxt()?
# np.savetxt() is used to save NumPy arrays into text files, such as .csv and .txt files

# In simple words, suppose you load a dataset, clean it, remove invalid values and perform calculations. Now you want to save those results permanently into another file.

# np.savetxt(fname, 
#                X,
#      fmt='%.18e', 
#    delimiter=' ',
#        header='', 
#        footer='', 
#       comments='# ')

# Parameter	        Description
# fname	        File name or file path
# X	            Array you want to save
# fmt	        Format of the values
# delimiter 	Separator between values
# header	    Column names
# footer	    Text at the end of the file
# comments	    Prefix added to header and footer

import numpy as np

data = np.array([10, 20, 30, 40, 50])

np.savetxt("numbers.txt", data, fmt="%d")

#Save a 2D array into CSV
data = np.array([
    [101, 5, 500],
    [102, 3, 800],
    [103, 7, 900]
])

np.savetxt(
    "sales.csv",
    data,
    delimiter=",",
    fmt="%d"
)

# Exercise 1 — Basic saving

marks = np.array([45, 67, 89, 76, 90])

# Save the array into "marks.csv" using integer format.
np.savetxt("marks.csv", marks, fmt="%d")

# Exercise 2 — Sales dataset

ProductID = np.array([101, 102, 103, 104])
Quantity = np.array([5, 8, 3, 7])
Price = np.array([450.50, 780.25, 999.99, 350.75])

# 1. Calculate Revenue.
Revenue = Quantity * Price
# 2. Combine all four arrays using np.column_stack().
data = np.column_stack((ProductID, Quantity, Price, Revenue))
# 3. Save the result into "sales_report.csv".
np.savetxt("sales_report.csv", data, delimiter=",", fmt="%.2f")
# 4. Add appropriate column names.
np.savetxt("sales_report.csv", data, delimiter=",", header="ProductID,Quantity,Price,Revenue", comments="")
# 5. Keep Price and Revenue to 2 decimal places.
np.savetxt("sales_report.csv", data, delimiter=",", fmt=["%d", "%d", "%.2f", "%.2f"], header="ProductID,Quantity,Price,Revenue", comments="")

# Exercise 3 — Employee dataset

# 1. Filter employees who work in the IT department.
data = np.genfromtxt(
    "data/employees.csv",
    delimiter=",",
    names=True,
    dtype=None,
    encoding="utf-8"
    )
# 2. Retrieve their EmployeeID, Experience and Salary.
data = np.genfromtxt(
    "data/employees.csv",
    delimiter=",",
    names=True,
    dtype=None,
    encoding="utf-8"
)

# Filter IT employees
ITEmployees = data[data["Department"] == "IT"]

# Retrieve required columns
EmployeeID = ITEmployees["EmployeeID"]
Experience = ITEmployees["Experience"]
Salary = ITEmployees["Salary"]

# Combine columns
result = np.column_stack((
    EmployeeID,
    Experience,
    Salary
))

# Save CSV file
np.savetxt(
    "IT_employees.csv",
    result,
    delimiter=",",
    fmt=["%d", "%d", "%.2f"],
    header="EmployeeID,Experience,Salary",
    comments=""
)