#Computing the total and percentage based on grades received

#First, input the user's marks in 4 subjects:
s=0
for i in range(0,4):
    sub=int(input("Enter subject marks:"))
    s+=sub
per=(s/400)*100
if per>=90:
    grade="Grade A"
elif per>=80 and per<90:
    grade="Grade B"
elif per>=70 and per<80:
    grade="Grade C"
elif per>=60 and per<70:
    grade="Grade D"
elif per<60:
    grade="Fail"

print("Final grade:", grade)
