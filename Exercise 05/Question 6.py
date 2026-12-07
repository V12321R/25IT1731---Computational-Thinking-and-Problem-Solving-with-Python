#Question 6
#Two read two matrices from the user and perform
""" 1. Matrix Adddition
    2. Matrix Multiplication"""

#Reading rows and columns for the creation of 2 matrices

def read_matrix():
    global rows1, rows2, cols1, cols2
    rows1=int(input("Enter number of rows:"))
    cols1=int(input("Enter number of columns:"))

    rows2=int(input("Enter number of rows:"))
    cols2=int(input("Enter number of columns:"))

def display_matrix():
    global m1
    m1=[]
    global m2
    m2=[]

    for i in range(rows1):
        e=[]
        for j in range(cols1):
            a=int(input("Enter element:"))
            e.append(a)
        m1.append(e)

    print("User created matrix:", m1)

    #Creation of second matrix


    for i in range(rows2):
        e=[]
        for j in range(cols2):
            a=int(input("Enter element:"))
            e.append(a)
        m2.append(e)

    print("User created matrix:", m2)

def matrix_add(m1, m2):
    if rows1!=rows2 or cols1!=cols2:
        print("Matrix addition not possible")
        return
    m3=[]
    for i in range(rows1):
        rows3=[]
        for j in range(cols1):
            rows3.append(m1[i][j]+m2[i][j])
        m3.append(rows3)
    print("Matrix addition:", m3)

def matrix_mul(m1, m2):
    if cols1!=rows2:
        print("Matrix multiplcatin not possible")
        return
    m4=[]
    for i in range(rows1):
        rows4=[]
        for j in range(cols2):
            mul=0
            for k in range(rows2):
                mul+=m1[i][k]*m2[k][j]
            rows4.append(mul)
        m4.append(rows4)
    print("Matrix multiplication:",m4)
    

read_matrix()
display_matrix()
matrix_add(m1, m2)
matrix_mul(m1, m2)










        
