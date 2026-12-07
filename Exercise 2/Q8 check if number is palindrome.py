#To check if a number is a palindrome or not using 'while loop':

n=int(input("Enter a number:"))
# save the value of n in x and perform the computations with x as a temp variable
x=n

#now check for palindrome using while loop
rev=0
while x>0:
    d=x%10
    rev=d+rev*10
    x//=10
if rev==n:
    print(n, "is a palindrome")
else:
    print(n, "is not a palindrome")
