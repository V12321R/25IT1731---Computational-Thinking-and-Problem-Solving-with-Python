# Expense records
expenses = [
    ("Food", 450),
    ("Transport", 300),
    ("Accommodation", 1500),
    ("Shopping", 800),
    ("Food", 250),
    ("Transport", 200),
    ("Food", 350)
]

# a) Display records and calculate total expenditure
total = 0

print("Travel Expense Records:")

for category, amount in expenses:
    print(category, ":", amount)
    total += amount

print("\nTotal Expenditure: Rs.", total)

# b) Create category-wise expenditure dictionary
expense_dict = {}

for category, amount in expenses:
    if category in expense_dict:
        expense_dict[category] += amount
    else:
        expense_dict[category] = amount

# c) Display category-wise expenditure
print("\nCategory-wise Expenditure:")

for category, amount in expense_dict.items():
    print(category, ":", amount)

# Find category with highest expenditure
max_category = max(expense_dict, key=expense_dict.get)
max_amount = expense_dict[max_category]

print("\nHighest Expenditure:", max_category)
print("Highest Amount: Rs.", max_amount)

# d) Accept category through input
search_category = input("\nEnter expense category: ").strip().title()

if search_category in expense_dict:
    print("Amount spent on", search_category, ": Rs.",
          expense_dict[search_category])
else:
    print("Category not found!")

# e) Write records into file
with open("travel_expenses.txt", "w") as file:
    file.write("TRAVEL EXPENSE RECORDS\n")

    for category, amount in expenses:
        file.write(category + " : Rs. " + str(amount) + "\n")

    file.write("\nTotal Expenditure: Rs. " + str(total))
    file.write("\n\nCATEGORY-WISE SUMMARY\n")

    for category, amount in expense_dict.items():
        file.write(category + " : Rs. " + str(amount) + "\n")

    file.write("\nHighest Expenditure: " + max_category)
    file.write(" : Rs. " + str(max_amount))

# Read file
print("\nFile Contents:")

with open("travel_expenses.txt", "r") as file:
    print(file.read())