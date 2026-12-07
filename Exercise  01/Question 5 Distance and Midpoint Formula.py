#Python program to calculate the distance and midpoint between two points

"""Formula for distance between two points:
Distance=sqrt((x2-x1)^2 + (y2-y1)^2)
Formula for midpoint between two points:
Midpoint=((x1+x2)/2, (y1+y2)/2)"""

#First retrieve input for the four points: x1, x2, y1, y2
x1=int(input("Enter the value of x1:"))
x2=int(input("Enter the value of x2:"))
y1=int(input("Enter the value of y1:"))
y2=int(input("Enter the value of y2:"))

#now use distance formula:

distance=(((x2-x1)**2) + ((y2-y1)**2))**(1/2)
print("The distance between two points is:", distance, " units")

#now use midpoint formula

midpt=((x1+x2)/2, (y1+y2)/2)
print("The midpoint between two points is:", midpt)

