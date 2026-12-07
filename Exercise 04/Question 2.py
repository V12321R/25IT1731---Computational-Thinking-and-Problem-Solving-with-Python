#Question 2
#Read a string from the user and check whether it is a palindrome

s=input("Enter string:")
pal=s[::-1]
if s==pal:
    print("Palindrome")
else:
    print("Not a palindrome")

#More complicated method

print("Alternate method:")

w=input("Enter string for more complicated method:")
p=""
for i in range(len(w)-1, -1,-1):
    p+=w[i]
if p==w:
    print("Palindrome")
else:
    print("Not a palindrome")
