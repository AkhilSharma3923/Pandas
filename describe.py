# describe 
import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Age": [25, 30, 35, 40, 45],
    "City": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
    "Salary": [50000, 60000, 70000, 80000, 90000]
}

df = pd.DataFrame(data)
print("sample dataframe : ")
print(df)
# describe method is used to get the statistical summary of the numerical columns in the dataframe. It returns the count, mean, standard deviation, minimum, 25th percentile, 50th percentile (median), 75th percentile and maximum values of the numerical columns.
print("Descriptive statistics of the dataframe : ")
print(df.describe())