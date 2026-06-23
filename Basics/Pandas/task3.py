# Complete all 5 tasks:

# Inspection: Print shape, dtypes, and missing value counts per column.
# Missing data: Fill Salary with department median, YearsExp with overall median, PerfScore with overall mean (rounded to 1 decimal).
# loc/iloc: Using loc, extract all Engineers with Salary > 95000. Using iloc, extract the last 2 rows and first 3 columns.
# GroupBy: For each department, find: total salary bill, average PerfScore, and headcount. Use named aggregation.
# Merge: Left-join employees (after cleaning) with dept_info on Dept. Show which dept has no location match.

import pandas as pd
import numpy as np

employees = pd.DataFrame({
    'EmpID':      [101, 102, 103, 104, 105, 106],
    'Name':       ['Arjun', 'Priya', 'Ravi', 'Sara', 'Kabir', 'Neha'],
    'Dept':       ['Eng', 'Eng', 'HR', 'HR', 'Eng', 'HR'],
    'Salary':     [90000, 120000, 70000, np.nan, 95000, 80000],
    'YearsExp':   [3, 7, 2, 5, 4, np.nan],
    'PerfScore':  [88, 95, 72, 85, np.nan, 78]
})

dept_info = pd.DataFrame({
    'Dept':     ['Eng', 'HR', 'Finance'],
    'Location': ['Bangalore', 'Mumbai', 'Delhi'],
    'HeadCount':[50, 20, 15]
})

print(f"\nEmployee:")
print(f"Shape: {employees.shape}")
print(f"dtype: \n{employees.dtypes}")
print(f"Missing Values: \n{employees.isnull().sum()}")

print(f"\ndept_info:")
print(f"Shape: {dept_info.shape}")
print(f"dtype: \n{dept_info.dtypes}")
print(f"Missing Values: \n{dept_info.isnull().sum()}")

new_employees=employees.copy()
salary_median = new_employees.groupby('Dept')['Salary'].transform('median')    #transform gives row by row data
#directly insertable at same index

new_employees['Salary']=new_employees['Salary'].fillna(salary_median)  
# #Check
# print(f"Missing Values: \n{new_employees.isnull().sum()}")

new_employees['YearsExp']=new_employees['YearsExp'].fillna(new_employees['YearsExp'].median())      
#Check
# print(f"Missing Values: \n{new_employees.isnull().sum()}")

new_employees['PerfScore']=new_employees['PerfScore'].fillna(round(new_employees['PerfScore'].mean(),1))
print(employees)

print(f"\nEngineer with Salary > 95000: \n {new_employees.loc[(new_employees['Dept']=='Eng') & (new_employees['Salary']>95000)]}")

print(f"\nLast 2 rows and First 3 Columns: \n{new_employees.iloc[-2:,:3]}")

dept_summary=new_employees.groupby('Dept').agg(
    total_salary = ('Salary', 'sum'),
    avg_PerfScore = ('PerfScore', 'mean'),
    headcount= ('EmpID', 'count')
)
# dept_summary=pd.merge(dept_summary,dept_info[['Dept','HeadCount']], on='Dept', how='inner')

print(f"\nDept Summary: \n{dept_summary}")

merged=pd.merge(new_employees,dept_info, on='Dept', how='left')
print(f"Employees merged with dept_info: \n{merged}")

no_location = merged[merged['Location'].isnull()]
print(f"Dept with no location: \n{no_location}")