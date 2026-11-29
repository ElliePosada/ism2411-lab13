#reflection
## Reflection
#1.# A boolean filter allows you to select rows of data based on a specific condition. If the condition is true, the row is included. If it is false, the row is left out.

#2. #The difference between `df["revenue"]` and `df[["revenue"]]` is that the first returns a Series, while the second returns a DataFrame. This matters when you want to keep the data in a table format or perform operations that require a DataFrame.

#3. #I would choose pandas over Excel because it allows me to automate repetitive tasks. Instead of manually filtering and calculating data every time, I can reuse the same code on different datasets, which saves time.



# Exercise 1
import pandas as pd  

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2
south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# Exercise 3
top5 = df.sort_values('revenue', ascending=False).head(5)

print(top5)

# Exercise 4
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())

# Exercise 5
df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())

# Exercise 6
print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7
selected = df[['region', 'product', 'revenue']]

print(selected.shape)

# Exercise 8
df.to_csv('data/explored.csv', index=False)
