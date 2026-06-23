# 2. Given a DataFrame of students:
# ['student_id', 'subject', 'marks']

# 👉 Tasks:

# Find the average marks per student
# Find the top scoring subject for each student
# Filter students whose average marks > 75

import pandas as pd

df = pd.DataFrame({
    "student_id": [1, 1, 1, 2, 2, 3, 3],
    "subject": ["Math", "Science", "English", "Math", "Science", "Math", "English"],
    "marks": [80, 90, 70, 60, 75, 95, 85]
})

df['avg']=df.groupby('student_id')['marks'].mean()

top_idx = df.groupby("student_id")["marks"].idxmax()
top_subjects = df.loc[top_idx, ["student_id", "subject", "marks"]]   #.loc(rows,columns)

filter=df.loc[df['avg']>75]
print(filter)

# 3. What is the difference between loc[] and iloc[] in Pandas? Explain with examples and when you would use each.
#loc[] uses labelled index, iloc[] uses numbered indexes