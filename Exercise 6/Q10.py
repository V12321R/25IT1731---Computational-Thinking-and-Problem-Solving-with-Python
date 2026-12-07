#Question 10

student_marks={
    "Arun":85,
    "Priya":92,
    "Kavin":85,
    "Meena":78,
    "Divya":92,
    "Rahul":88
}

mark=int(input("Enter a mark: "))
flag=False
for name,marks in student_marks.items():
    if marks==mark:
        print(name)
        flag=True

if flag==False:
    print("No student found with the given mark.")
