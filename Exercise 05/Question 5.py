#Question 5
#Displaying students' marks using a Nested List

marks = [ 
    [78, 85, 91], 
    [62, 74, 69], 
    [88, 92, 95], 
    [45, 67, 58], 
    [90, 81, 87] 
]

for i in marks:
    print("Student marks:", i)
    
for i in range(len(marks)):
    total=0
    for j in range(len(marks[0])):
        total+=marks[i][j]
    print("Total:", total)
    print("Average:",total/len(marks[0]))
        
