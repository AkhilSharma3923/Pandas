# describe 
import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Age": [25, 30, 35, 40, 45],
    "City": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
    "Salary": [50000, 60000, 70000, 80000, 90000]
}

# shape and columns 
df = pd.DataFrame(data)
print(df)
print("shape of the dataframe : ", df.shape)
print("columns of the dataframe : ", df.columns.tolist())