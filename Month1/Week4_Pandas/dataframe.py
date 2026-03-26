# Problem Statement: 
# 1. Create a Pandas DataFrame from a dictionary of clinical data.
# 2. Add a new column 'Risk_Score' which is Heart_Rate / Age.
# 3. Filter the DataFrame to show only patients over age 60.

import pandas as pd

# Dummy Data
raw_data = {
    'Patient_ID': ['P1', 'P2', 'P3', 'P4'],
    'Age': [45, 72, 34, 65],
    'Heart_Rate': [72, 88, 62, 95]
}

# 1. Create the DataFrame
df = pd.DataFrame(raw_data)

# TODO: WRITE YOUR LOGIC HERE
# 1. Create a new column 'Risk_Score'. 
#    Logic: df['Heart_Rate'] divided by df['Age']
df['Risk_Score'] = df['Heart_Rate']/df['Age']

# 2. Create a new DataFrame 'seniors' by filtering 'df' where 'Age' > 60
seniors = df[df['Age']>60]

# HALT: Print the 'seniors' DataFrame.
print(seniors)