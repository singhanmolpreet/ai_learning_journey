import pandas as pd
from sklearn.impute import SimpleImputer

df = pd.read_csv('Datasets/titanic_toy.csv')
df.info()

print(df.isnull().mean()*100)