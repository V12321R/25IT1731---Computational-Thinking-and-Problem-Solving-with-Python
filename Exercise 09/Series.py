
import pandas as pd

# Series Creation and Operations

# a) Create a rainfall Series
rainfall = pd.Series(
    [12, 0, 25, 8, 45, 0, 18],
    index=['Monday', 'Tuesday', 'Wednesday',
           'Thursday', 'Friday', 'Saturday', 'Sunday']
)

print("Rainfall Series:")
print(rainfall)

# b) Display rainfall values and index
print("\nRainfall values:")
print(rainfall.values)

print("\nRainfall index:")
print(rainfall.index)

# c) Display rainfall on Wednesday
print("\nRainfall on Wednesday:")
print(rainfall['Wednesday'])

# d) Display rainfall from Tuesday to Friday
print("\nRainfall from Tuesday to Friday:")
print(rainfall["Tuesday":"Friday"])

# e) Display days with rainfall greater than 15 mm
print("\nRainfall greater than 15 mm:")
print(rainfall[rainfall > 15])

# f) Calculate total rainfall
print("\nTotal rainfall:")
print(rainfall.sum())

# g) Calculate average, maximum and minimum rainfall
print("\nAverage rainfall:", rainfall.mean())
print("Maximum rainfall:", rainfall.max())
print("Minimum rainfall:", rainfall.min())

# h) Add 5 mm to each day's rainfall
print("\nAdd 5 mm to each day's rainfall:")
print(rainfall + 5)

# i) Display days with no rainfall
print("\nDays with no rainfall:")
print(rainfall[rainfall == 0])

# j) Add a new entry
print("\nAdd a new entry:")
rainfall["Monday (Next Week)"] = 30
print(rainfall)

# k) Delete Saturday's record
print("\nDelete Saturday's record:")
rainfall = rainfall.drop("Saturday")
print(rainfall)

# l) Sort rainfall values in descending order
print("\nSort by rainfall in descending order:")
print(rainfall.sort_values(ascending=False))

# m) Sort day labels alphabetically
print("\nSort by day labels alphabetically:")
print(rainfall.sort_index())
