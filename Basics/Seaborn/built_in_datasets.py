#Built-in Datasets

import seaborn as sns

sns.get_dataset_names()   # WHAT: Returns list of available datasets.
                          # WHY: Helps you discover what datasets exist.
                          # IMPACT: You don’t need to guess dataset names.
                          
df = sns.load_dataset("titanic")   # WHAT: Load dataset.
                                  # WHY: Use real-world dataset.
                                  # IMPACT: Enables analysis.

print(df.head(5))                          # WHAT: Show first 5 rows.
                                  # WHY: Inspect structure.
                                  # IMPACT: Understand columns quickly.

df.info()                          # WHAT: Show data types + nulls.
                                  # WHY: Data inspection.
                                  # IMPACT: Helps preprocessing.