#Question 2:

student = {"Name": "Priya", "Age": 19, "Department": "CSE", "Mark": 92}

#a:
for i in student.keys():
    print(i, end=";")
print()
for j in student.values():
    print(j, end=";")

#b:
print()
print(student.items())

#c:
for i in student:
    print(i, ":", student[i])
    
