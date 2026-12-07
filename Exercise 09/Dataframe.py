
import pandas as pd

data = {
    'Consumer_ID': [101, 102, 103, 104, 105, 106, 106, 107],
    'Consumer_Name': ['Arun', 'Priya', 'Kumar', 'Divya',
                      'Rahul', 'Meena', 'Meena', 'Suresh'],
    'Area': ['Adyar', 'Velachery', 'Tambaram', 'Adyar',
             'Velachery', 'Tambaram', 'Tambaram', 'Adyar'],
    'Units_Consumed': [250, None, 180, 320, None, 210, 210, 280],
    'Bill_Amount': [1250, 900, None, 1600, 1100, None, None, 1400],
    'Billing_Month': ['January', 'January', 'January', 'January',
                      'February', 'February', 'February', 'February']
}

df = pd.DataFrame(data)

# 1) DataFrame Creation and Inspection

print("\n1. DataFrame Creation and Inspection")

# a) Display the DataFrame
print("\nDataFrame:")
print(df)

# b) Display column names
print("\nColumn names:")
print(df.columns)

# c) Display dimensions
print("\nDataFrame dimensions:")
print(df.shape)
print("Rows:", df.shape[0], "Columns:", df.shape[1])

# d) Display first five and last three records
print("\nFirst five records:")
print(df.head(5))

print("\nLast three records:")
print(df.tail(3))

# e) Display data types and descriptive statistics
print("\nData types:")
print(df.dtypes)

print("\nDescriptive statistics:")
print(df.describe())

# f) Retrieve selected columns
print("\nConsumer Name, Area and Units Consumed:")
print(df[["Consumer_Name", "Area", "Units_Consumed"]])

# g) Display consumers whose consumption is greater than 200
print("\nConsumers whose consumption is greater than 200:")
print(df[df["Units_Consumed"] > 200])


# 2) Data Manipulation - Update, Insert and Delete Operations

print("\n\n2. Data Manipulation")

df2 = df.copy()

# a) Update electricity consumption of consumer 103
print("\nUpdate consumption of consumer 103:")
df2.loc[df2["Consumer_ID"] == 103, "Units_Consumed"] = 200
print(df2)

# b) Insert Revised_Bill column with 5% additional charge
print("\nInsert Revised_Bill column:")
df2["Revised_Bill"] = df2["Bill_Amount"] * 1.05
print(df2)

# c) Insert a new consumer record
print("\nInsert new consumer record:")

new_record = {
    'Consumer_ID': 108,
    'Consumer_Name': 'Lakshmi',
    'Area': 'Velachery',
    'Units_Consumed': 300,
    'Bill_Amount': 1500,
    'Billing_Month': 'February',
    'Revised_Bill': 1500 * 1.05
}

df2.loc[len(df2)] = new_record
print(df2)

# d) Update billing month of consumer 104
print("\nUpdate billing month of consumer 104:")
df2.loc[df2["Consumer_ID"] == 104, "Billing_Month"] = "February"
print(df2)

# e) Delete Consumer_ID column
print("\nDelete Consumer_ID column:")
df2 = df2.drop("Consumer_ID", axis=1)
print(df2)


# 3) Statistical Operations

print("\n\n3. Statistical Operations")

# Use the original dataset for statistical calculations

# a) Calculate average electricity consumption
print("\nAverage electricity consumption:")
print(df["Units_Consumed"].mean())

# b) Calculate median electricity consumption
print("\nMedian electricity consumption:")
print(df["Units_Consumed"].median())

# c) Display maximum and minimum electricity consumption
print("\nMaximum electricity consumption:")
print(df["Units_Consumed"].max())

print("Minimum electricity consumption:")
print(df["Units_Consumed"].min())

# d) Calculate total electricity units consumed
print("\nTotal electricity units consumed:")
print(df["Units_Consumed"].sum())

# e) Calculate average and total EB bill amount
print("\nAverage EB bill amount:")
print(df["Bill_Amount"].mean())

print("Total EB bill amount:")
print(df["Bill_Amount"].sum())


# 4) Data Cleaning

print("\n\n4. Data Cleaning")

df3 = df.copy()

# a) Display missing values
print("\nMissing values:")
print(df3.isnull())

# b) Count missing values in each column
print("\nMissing values count:")
print(df3.isnull().sum())

# c) Replace missing Units_Consumed values with the average
print("\nReplace missing Units_Consumed values with average:")
df3["Units_Consumed"] = df3["Units_Consumed"].fillna(
    df3["Units_Consumed"].mean()
)
print(df3)

# d) Forward fill missing Bill_Amount values
print("\nForward fill missing Bill_Amount values:")
df3["Bill_Amount"] = df3["Bill_Amount"].ffill()
print(df3)

# e) Remove duplicate records
print("\nRemove duplicate records:")
df3 = df3.drop_duplicates()
print(df3)


# 5) Grouping and Aggregation

print("\n\n5. Grouping and Aggregation")

# Use the original dataset for grouping operations

# a) Group consumer records based on Area
print("\nGroup consumer records based on Area:")

grouped = df.groupby("Area")

for area, group in grouped:
    print("\n", area)
    print(group)

# b) Calculate average electricity consumption in each area
print("\nAverage electricity consumption in each area:")
print(df.groupby("Area")["Units_Consumed"].mean())

# c) Calculate total electricity units consumed during each month
print("\nTotal electricity consumption during each month:")
print(df.groupby("Billing_Month")["Units_Consumed"].sum())

# d) Count consumer records in each area
print("\nConsumer record count in each area:")
print(df.groupby("Area").size())

# e) Perform area-wise aggregation
print("\nArea-wise aggregation:")

result = df.groupby("Area").agg({
    "Units_Consumed": ["mean", "max"],
    "Bill_Amount": "sum"
})

print(result)
