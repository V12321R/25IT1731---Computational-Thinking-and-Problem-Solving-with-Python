#Question 10
#Rainway application schedule using Nested Tuples

trains=(
    (12601, "Chennai Express", "Bengaluru", "06:00"),
    (12602, "Coastal Express", "Hyderabad", "08:30"),
    (12603, "City Express", "Coimbatore", "10:15"),
    (12604, "Intercity Express", "Madurai", "14:00")
    )
#a:
print("Train name:", trains[0][1], "\nDestination:", trains[0][2])

#b:
print("Third train details:",trains[2])

#c:
Train1, Train2, Train3, Train4=trains
l=["Train number:", "Train name:", "Destination:", "Departure time:"]
print("Train details:")
print("Train 1 details:")
for i in range(len(Train1)):
    print(l[i], ":", Train1[i])
print("Train 2 detils:")
for i in range(len(Train2)):
    print(l[i], ":", Train2[i])
print("Train 3 details:")
for i in range(len(Train3)):
    print(l[i], ":", Train3[i])
print("Train 4 details:")
for i in range(len(Train4)):
    print(l[i], ":", Train4[i])

#d

d=input("Enter destination:")
for i in range(len(trains)):
    if trains[i][2].lower()==d.lower():
        print("Details of selected travel:", trains[i])

#e

print("Train numbers:")
for i in range(len(trains)):
    print(trains[i][0])

#f

print("Total number of trains in the schedule:", len(trains))


