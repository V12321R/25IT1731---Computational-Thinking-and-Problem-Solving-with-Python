#Question 9

students={
    "101":{"Name":"Arun","Python":{"CAT1":80,"CAT2":85},"Java":{"CAT1":75,"CAT2":90}},
    "102":{"Name":"Priya","Python":{"CAT1":92,"CAT2":95},"Java":{"CAT1":88,"CAT2":91}}
}

#a) 
print("All Student Details:")
for reg,details in students.items():
    print(reg,details)

#b) 
print("\nPython CAT1 mark:",students["101"]["Python"]["CAT1"])

#c) 
students["102"]["Java"]["CAT2"]=96
print("\nUpdated Priya's Java CAT2 mark:",students["102"]["Java"]["CAT2"])

#d)
students["103"]={
    "Name":"XYZ",
    "Python":{"CAT1":67,"CAT2":90},
    "Java":{"CAT1":80,"CAT2":87}
}

print("\nNew Student Details:",students["103"])

#e) 
totals={}

for reg,details in students.items():
    total=details["Python"]["CAT1"]+details["Python"]["CAT2"]+details["Java"]["CAT1"]+details["Java"]["CAT2"]
    totals[reg]=total
    print(details["Name"],"=",total)

#f) 
highest=max(totals,key=totals.get)
print("\nHighest Total:")
print(students[highest]["Name"],"=",totals[highest])
