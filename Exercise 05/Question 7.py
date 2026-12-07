#Question 7

#Transpose of a matrix

m=[
    [1,2],
    [3,4],
    [5,6]
    ]
tr=[]
rows=len(m)
cols=len(m[0])


for j in range(cols):
    e=[]
    for i in range(rows):
        e.append(m[i][j])
    tr.append(e)
    
print("Matrix:",m)
print("Transposed matrix:", tr)

    
