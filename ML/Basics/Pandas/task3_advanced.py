# Stretch Task: Redo the GroupBy summary but this time:

# Add a column salary_vs_dept_avg to new_employees showing each person's salary minus their department average (use transform)
# Rank employees within each department by PerfScore descending (use groupby + rank)
# Do both in 2 lines without any loops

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

new_employees=employees.copy()
salary_median = new_employees.groupby('Dept')['Salary'].transform('median')    #transform gives row by row data
#directly insertable at same index

new_employees['Salary']=new_employees['Salary'].fillna(salary_median)  

new_employees['YearsExp']=new_employees['YearsExp'].fillna(new_employees['YearsExp'].median())      

new_employees['PerfScore']=new_employees['PerfScore'].fillna(round(new_employees['PerfScore'].mean(),1))

dept_summary=new_employees.groupby('Dept').agg(
    total_salary = ('Salary', 'sum'),
    avg_PerfScore = ('PerfScore', 'mean'),
    headcount= ('EmpID', 'count'),
)
new_employees['Dept_Salary_Mean']=new_employees.groupby('Dept')['Salary'].transform('mean')

new_employees['salary_vs_dept_avg'] = (
    new_employees['Salary']
    - new_employees.groupby('Dept')['Salary'].transform('mean')
)

new_employees["PerfScore Rank"]=new_employees.groupby('Dept')['PerfScore'].rank(ascending=False)
print(f'\nRank Employees within Dept by PerfScore: \n{new_employees.sort_values('PerfScore Rank')}')

print(f"\nDept Summary: \n{dept_summary}")