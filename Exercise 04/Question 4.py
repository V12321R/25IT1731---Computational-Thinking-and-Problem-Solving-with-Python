#Question 4
#To read a string and count the number of:
"""Uppercase
    Lowercase
    Digits
    Special characters"""

s=input("Enter string:")
up=low=dig=sp=0
for i in s:
    if i.isupper():
        up+=1
    if i.islower():
        low+=1
    if i.isdigit():
        dig+=1
    if i.isalnum()==False:
        sp+=1
print("Uppercase:", up, "\nLowercase:", low, "\nDigits:",dig, "\nSpecial characters",sp)
