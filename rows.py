# head() & tail() methods are used to get the first n rows and last n rows of the DataFrame respectively. By default, both methods return 5 rows. 

import pandas as pd


df = pd.read_json('sample_Data.json')

# display the first 5 rows of the dataframe
print(df.head(5))

# display last 5 rows
print(df.tail(5))

#  info method :- 1) no of rows and columns 2) column names 3) data types of each column 4) number of non-null values in each column 5) memory usage of the dataframe