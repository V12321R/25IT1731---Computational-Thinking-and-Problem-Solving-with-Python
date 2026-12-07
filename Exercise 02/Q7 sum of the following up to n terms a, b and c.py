#Sum of series up to n terms.. :p

n=int(input("Enter the number of terms:"))

#a) 2 + 4 + 6 + .... + n terms :)

sumA=0
for i in range(2, 2*n+1, 2):
    sumA+=i
print("a) Sum of the above to n terms:", sumA)

#b) 1 + x^2/2 + x^3/3 + ..... + x^n/n

sumB=1
x=int(input("Enter the value of the base/x:"))
for i in range(2, n+1):
    sumB+=(x**i)/i
print("b) Sum of the above n terms:", sumB)

#c) x - x^2/2 + x^3/3 - x^4/4 + .... up to n terms

sumC=0
x=int(input("Enter the value of the base/x:"))
for i in range(1, n):
    sumC+=((-1)**(i+1))*(x**i)/i
print("c) Sum of the above n terms:", sumC)
