import pandas as pd
import numpy as np

# 1. SETUP: Create DataFrames (Simulating loading CSVs)
scores_data = {
    'student_id': ['S01', 'S02', 'S03', 'S04', 'S01', 'S05'],
    'name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Alice', 'Ethan'],
    'theory': [85, 40, np.nan, 78, 85, 92],
    'practical': [90, 50, 85, 70, 90, np.nan],
    'subject': ['Math', 'Science', 'Math', 'Science', 'Math', 'English']
}

demo_data = {
    'student_id': ['S01', 'S02', 'S03', 'S04', 'S05'],
    'attendance_pct': [95, 60, 88, 72, 98],
    'region': ['North', 'South', 'East', 'West', 'North']
}

df_scores = pd.DataFrame(scores_data)
df_demo = pd.DataFrame(demo_data)

# --- TASK 3.1: DATA CLEANING ---

# 1. Merge datasets on student_id
merged=pd.merge(df_scores,df_demo, how="inner", on="student_id")

# 2. Drop duplicates (Alice is repeated)


# 3. Handle missing values (Fill NaN in theory/practical with the column mean)
merged['theory']=merged['theory'].fillna(merged['theory'].mean())
merged['practical']=merged['practical'].fillna(merged['practical'].mean())

# 4. Create 'final_score' = 0.7 * theory + 0.3 * practical

# --- TASK 3.2: TRANSFORMATIONS ---

# 1. Group by 'subject' and compute average for 'theory' and 'practical'
# 2. Use pivot_table to show subject-wise average 'final_score'
# 3. Identify students with 'attendance_pct' < 75 (Filtering)

# Print results to verify
print("Cleaned Dataset:")
# print(df_final.head())