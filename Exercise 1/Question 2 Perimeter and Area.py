#to compute the perimeter and area of each shape according to what the engineers require
#SQUARE PLOT:
print("SQUARE:")
side=float(input("Enter the side of the square plot:"))
per=4*side
area=side*side
print("Perimeter of the squaree plot:", per)
print("Area of the square plot:",area)
print()

#RECTANGULAR PLOT
print("RECTANGLE:")
l=float(input("Enter the length of the rectangular plot:"))
b=float(input("Enter the breadth of the rectangular plot:"))
per=2*(l+b)
area=l*b
print("Perimeter of the rectangular plot:", per)
print("Area of the rectangular plot:", area)
print()

#TRIANGULAR PLOT
print("TRIANGLE:")
B=float(input("Enter the base of the triangular plot:"))
H=float(input("Enter the height of the triangular plot:"))
area=1/2*B*H
print("Area of the triangular plot:",area)
print()
