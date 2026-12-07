#Question 2
#Finding repeated product IDs scanned at a supermarket

products=[101, 102, 103, 101, 104, 102, 105, 101]

repeated=[]
for p in products:
    if products.count(p)>1 and p not in repeated:
        repeated.append(p)

print("Scanned products:",products)
print("Product IDs scanned more than once:",repeated)
