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

