#Question 3
#Find the number of times a character occurs in a string
#That is, without the use of in-built function count() method

s=input("Enter string:")
char=input("Enter the character you wish to count:")
c=0
for i in s:
    if i==char:
        c+=1
print("Number of occurrences of", char, "is:", c)
