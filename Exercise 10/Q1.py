#1. Student Examination Result Processing
"""A college wants to develop a Python program to process the examination marks of a student using 
command-line arguments. Write a Python program to perform the following operations:
a) Accept the student's name, register number and marks in three subjects through command-line 
arguments.
b) Display the student details and the marks entered.
c) Calculate and display the total and average marks.
d) Determine whether the student has passed or failed. A student must score at least 40 marks in each 
subject to pass.
e) Assign a grade based on the average marks: Average ≥ 90 – Grade A, Average ≥ 75 – Grade B, 
Average ≥ 60 – Grade C, Average ≥ 40 – Grade D, otherwise Grade F.
f) Display the student details, total, average, result and grade in a properly formatted manner."""

import sys

# Check the number of command-line arguments
if len(sys.argv) != 6:
    print("Usage: python Q1.py <Name> <Register_No> <Mark1> <Mark2> <Mark3>")
    sys.exit()

# Accept student details and marks
name = sys.argv[1]
reg_no = sys.argv[2]
mark1 = float(sys.argv[3])
mark2 = float(sys.argv[4])
mark3 = float(sys.argv[5])

# Calculate total and average
total = mark1 + mark2 + mark3
average = total / 3

# Determine pass or fail
if mark1 >= 40 and mark2 >= 40 and mark3 >= 40:
    result = "PASS"
else:
    result = "FAIL"

# Assign grade based on average
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "F"

# Display student examination report
print("\nSTUDENT EXAMINATION RESULT")
print("--------------------------")
print("Student Name :", name)
print("Register No  :", reg_no)
print("Subject 1    :", mark1)
print("Subject 2    :", mark2)
print("Subject 3    :", mark3)
print("Total Marks  :", total)
print("Average      :", round(average, 2))
print("Result       :", result)
print("Grade        :", grade)
