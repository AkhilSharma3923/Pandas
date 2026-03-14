import pandas as pd
# cleaning the data

# 1) handling missing values
# is null() method is used to check for missing values in the dataframe. It returns a boolean dataframe where True indicates the presence of a missing value and False indicates the absence of a missing value.
# df.isnull()
# isnull.sum() method is used to get the count of missing values in each column of the dataframe. It returns a series where the index is the column names and the values are the count of missing values in each column.
# df.isnull().sum()

# 2) : - handling duplicates
# dropna() method is used to drop the rows with missing values from the dataframe. It returns a new dataframe with the rows containing missing values removed.
# df.dropna()

# 3) fill missing values
# fillna() method is used to fill the missing values in the dataframe with a specified value. It returns a new dataframe with the missing values filled.
# df.fillna(0) # this will fill the missing values with 0

# ffill() method is used to fill the missing values in the dataframe with the previous value in the same column. It returns a new dataframe with the missing values filled.
# df.ffill() # this will fill the missing values with the previous value in the same column

# bfill() method is used to fill the missing values in the dataframe with the next value in the same column. It returns a new dataframe with the missing values filled.
# df.bfill() # this will fill the missing values with the next value in the same


# handleing duplicates
# duplicated() method is used to check for duplicate rows in the dataframe. It returns a boolean series where True indicates the presence of a duplicate row and False indicates the absence of a duplicate row.
# df.duplicated()
# drop_duplicates() method is used to drop the duplicate rows from the dataframe. It returns a new dataframe with the duplicate rows removed.
# df.drop_duplicates()


# data type conversion
# astype() method is used to convert the data type of a column in the dataframe. It returns a new dataframe with the specified column converted to the desired data type.
# df['Age'] = df['Age'].astype(float) # this will convert the Age column to float data type