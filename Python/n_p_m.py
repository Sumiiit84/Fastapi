import numpy as np
import pandas as pd
data = pd.read_csv('students.csv')
# This will create a array
arr = np.array(data)
print(arr[0 : 5])

# Define a rows and columns
print(arr.shape)

#gives a total elements
print(arr.size)

print(np.sqrt(arr[0, 4]))

df = pd.DataFrame(data)
print(df)

print(df.info())

print(df.describe())

print(df.columns)

print(df.isnull())

print(df.isnull().sum())

df = df.fillna('SUMIT')
print(df)