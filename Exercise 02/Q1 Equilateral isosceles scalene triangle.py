#program to identify the type of triangle
#first input the 3 sides of the triangle:
a=int(input("Enter the first side of the triangle:"))
b=int(input("Enter the second side of the triangle:"))
c=int(input("Enter the third side of the triangle:"))

#second, we are to check if the sides are valid; that is, if the shape even forms a triangle:
if a+b>c and b+c>a and c+a>b:
    if a==b and b==c:
        print("Equilateral triangle")

    elif a==b or b==c or c==a:
        print("Isosceles triangle")

    else:
        print("Scalene triangle")
else:
    print("Invalid")
