import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Age": [25, 30, 35, 40, 45],
    "City": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
}
df = pd.DataFrame(data)
print(df)

# save the dataframe to a csv file
# df.to_csv('output.csv', index=False)
# save the dataframe to an excel file
# df.to_excel('output.xlsx', index=False)
# save the dataframe to a json file
df.to_json('output.json', index=False)



# query rules 
df.query('Age > 30')
df.query("aqi > 100 & temperature > 30")


# data clenaing 
