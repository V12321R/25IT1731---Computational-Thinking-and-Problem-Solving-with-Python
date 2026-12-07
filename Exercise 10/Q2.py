import sys

# Check the number of command-line arguments
if len(sys.argv) != 5:
    print("Usage: python Q2.py <Customer_Name> <Product_Name> <Unit_Price> <Quantity>")
    sys.exit()

# Accept customer and product details
customer_name = sys.argv[1]
product_name = sys.argv[2]
unit_price = float(sys.argv[3])
quantity = int(sys.argv[4])

# Calculate purchase amount
purchase_amount = unit_price * quantity

# Calculate discount rate
if purchase_amount >= 10000:
    discount_rate = 15
elif purchase_amount >= 5000:
    discount_rate = 10
elif purchase_amount >= 2000:
    discount_rate = 5
else:
    discount_rate = 0

# Calculate discount amount
discount_amount = purchase_amount * discount_rate / 100

# Calculate final bill
final_amount = purchase_amount - discount_amount

# Display shopping bill
print("\nSHOPPING BILL")
print("-------------")
print("Customer Name   :", customer_name)
print("Product Name    :", product_name)
print("Unit Price      : Rs.", round(unit_price, 2))
print("Quantity        :", quantity)
print("Purchase Amount : Rs.", round(purchase_amount, 2))
print("Discount Rate   :", discount_rate, "%")
print("Discount Amount : Rs.", round(discount_amount, 2))
print("Final Bill      : Rs.", round(final_amount, 2))