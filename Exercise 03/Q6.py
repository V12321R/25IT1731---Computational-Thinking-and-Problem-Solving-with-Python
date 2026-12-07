
#recursive function factorial(n)

def factorial(n):
    fact=0
    if n==0:
        return 1
    else:
        fact=n*factorial(n-1)
    return fact

n=int(input("Enter number:"))

if n<0:
    print("Enter a non-negative number")
else:
    sumq=0
    for i in range(1, n+1):
        sumq+=i/factorial(i)
    print("Final sum:", sumq)
