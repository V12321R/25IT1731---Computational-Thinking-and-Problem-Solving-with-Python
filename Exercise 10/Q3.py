# Member records
members = [
    (101, "Arun", 12),
    (102, "Priya", 8),
    (103, "Karthik", 15),
    (104, "Meena", 5),
    (105, "Rahul", 10)
]

# a) Display all member records
print("Member Records:")

for member in members:
    print(member)

# b) Create dictionary using Member ID as key
member_dict = {}

for member_id, name, games in members:
    member_dict[member_id] = (name, games)

print("\nMember Dictionary:")
print(member_dict)

# c) and d) Calculate and display membership fees
fees = {}

print("\nMembership Fee Details:")

for member_id, (name, games) in member_dict.items():
    fee = games * 100
    fees[member_id] = fee

    print("Member Name:", name)
    print("Games Played:", games)
    print("Membership Fee: Rs.", fee)
    print()

# e) Find member with maximum games
max_member = max(members, key=lambda member: member[2])

print("Member with Maximum Games:")
print("Member ID:", max_member[0])
print("Member Name:", max_member[1])
print("Games Played:", max_member[2])

# f) Search member using input
search_id = int(input("\nEnter Member ID to search: "))

if search_id in member_dict:
    name, games = member_dict[search_id]
    fee = fees[search_id]

    print("\nSearched Member Details:")
    print("Member ID:", search_id)
    print("Member Name:", name)
    print("Games Played:", games)
    print("Membership Fee: Rs.", fee)
else:
    print("Member ID not found!")

# g) Write member details into file
with open("members.txt", "w") as file:
    file.write("SPORTS CLUB MEMBERSHIP DETAILS\n")

    for member_id, (name, games) in member_dict.items():
        fee = fees[member_id]

        file.write("\nMember ID: " + str(member_id))
        file.write("\nMember Name: " + name)
        file.write("\nGames Played: " + str(games))
        file.write("\nMembership Fee: Rs. " + str(fee))
        file.write("\n")

# h) Read and display file contents
print("\nFile Contents:")

with open("members.txt", "r") as file:
    print(file.read())