#Question 8:
#Bank account details using a nested dictionary

accounts={
    "1001": {"name": "Arun", "balance": 5000},
    "1002": {"name": "Priya", "balance": 8000},
    "1003": {"name": "Kumar", "balance": 3000}
    }

#a:
accno=input("Enter an account number:")
if accno in accounts:
    print("Name:",accounts[accno]["name"])
    print("Balance:",accounts[accno]["balance"])
else:
    print("Account holder not found")

#b:
if accno in accounts:
    amt=int(input("Enter amount to deposit:"))
    if amt>0:
        accounts[accno]["balance"]+=amt
        print("Deposit successful. New balance:",accounts[accno]["balance"])
    else:
        print("Deposit amount must be positive")

#c:
if accno in accounts:
    amt=int(input("Enter amount to withdraw:"))
    if amt<=0:
        print("Withdrawal amount must be positive")
    elif amt<=accounts[accno]["balance"]:
        accounts[accno]["balance"]-=amt
        print("Withdrawal successful. New balance:",accounts[accno]["balance"])
    else:
        print("Insufficient balance")

#d:
print("All account holders and balances:")
for i in accounts:
    print(accounts[i]["name"],":",accounts[i]["balance"])

#e:
total=0
for i in accounts:
    total+=accounts[i]["balance"]
print("Total amount in all accounts:",total)