import pandas as pd
import numpy as np  

# # read data from csv file into a dataframe

# # df = pd.read_csv('sales_data_sample.csv', encoding='latin1')


# # read exel data 
df = pd.read_excel("SampleSuperstore.xlsx")

# # read data from json file into a dataframe
# # df = pd.read_json('sample_Data.json')

# # display the first 5 rows of the dataframe
print(df)



# # series :- 
# s = pd.Series([1, 2, 3, 4, 5])
# # label index
# p = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])
# print(p)
# print(p['c'])
# # print(s)
# # print(type(s))
# # print(s[3])


# # vectorized operations in series
# s1 = pd.Series([1, 2, 3, 4, 5])
# s2 = pd.Series([10, 20, 30, 40, 50])
# # addition
# s3 = s1 + s2
# print(s3)

# # subtraction
# s4 = s1 - s2
# print(s4)



# # dataframe :- 2d data structure with rows and columns

# data = {
#     "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
#     "Age": [25, 30, 35, 40, 45],
#     "City": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
# }

# df = pd.DataFrame(data)
# print(df)
# print(df.columns)
# print(df.index)


# # create a dataframe from a numpy array
# num_array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# df2 = pd.DataFrame(num_array, columns=['A', 'B', 'C'])
# print(df2)



# # methods of dataframe
# # head() - returns the first n rows of the dataframe
# print(df.head(3))
# # tail() - returns the last n rows of the dataframe
# print(df.tail(2))
# # info() - provides a summary of the dataframe
# print(df.info())
# # describe() - provides statistical summary of the dataframe
# print(df.describe())
# # shape - returns the number of rows and columns in the dataframe
# print(df.shape)
# # columns - returns the column names of the dataframe
# print(df.columns)
# # index - returns the index of the dataframe
# print(df.index)
# # nuique() - returns the unique values in a column
# print(df['City'].unique())
# # sample() - returns a random sample of the dataframe
# print(df.sample(2))



# # indexing and selecting 
# df[["city" , "aqi"]] :- this is selceting multiple columns
# selecting single column
# df["city"] # this is selecting single column

# # selecting row 
# df.loc[0] # by label index
# # selecting row 
# df.loc[0:2]  :- where 0:2 is the label index of the rows we want to select also 0 is inclusive and 2 is inclusive
# # iloc - by integer index
# df.iloc[0] # first row
# df.iloc[0:2] # first two rows
# # cell - 
# df.loc[0, "city"] # first row and city column
# df.loc[0:2, ["city", "aqi"]] # first row and city column

# # at - by label index
# df.at[0, "city"] # first row and city column
# # iat - by integer index
# df.iat[0, 0] # first row and first column


# # flerting data 
# # flerting data 
# df[ df["aqi"] > 100][["city", "aqi"]]
# df[ ( df["aqi"] > 100 ) & (df["temperature"] > 30) ]



