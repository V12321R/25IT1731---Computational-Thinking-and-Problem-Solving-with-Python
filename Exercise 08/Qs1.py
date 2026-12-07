#Q1

import numpy as np

#given:
sales=np.array([120,85,150,60,120,200])

#a:

print("Sales data:", sales)
print("Dimension:",sales.ndim)
print("Shape and size:",sales.shape, sales.size)

#b:
print("First three sales:", sales[:4])
print("Last two sales:", sales[-2:])

#c:
print("Total quantity:",np.sum(sales))
print("Difference between the highest and lowest sales quantities:", np.max(sales)-np.min(sales))

#d:
print("Ascending order:",np.sort(sales))
print("Descending order:",np.sort(sales)[::-1])

#e:
print("Unique sales quantities:", np.unique(sales))
print("Indices of products in ascending order:", np.argsort(sales))

#f:
print("Sales more than 100 units:", sales[sales>100])

#g:
print("Indices of sales below 100 units:", np.where(sales<100)[0])
