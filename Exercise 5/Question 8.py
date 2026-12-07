#Question 8
#An online shopping application using a tuple to store details about a product

product=("Wireless Mouse", "Electronics", 799,4.5)

#a:
print("Product name:", product[0], "\nPrice:", product[2])

#b:
print(product[1:])

#c:
check=int(input("Enter a value:"))
if check in product:
    print("Yes, it is present")
else:
    print("Not present:")

#d:

print("The number of elements:", len(product))

#e:
name, cat, price, rate=product
print("The device name",name,"from the category of",cat,"has a price of",price,"and rating of",rate)

#f:
print("New details:")
discount=int(input("Enter discount percentage:"))
stock=int(input("Enter stock availability:"))
new=(discount,stock)
product_details=product+new
print(product_details)


