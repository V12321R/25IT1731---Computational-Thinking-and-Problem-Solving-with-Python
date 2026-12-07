#Question 6:
#Replacing every occurrence of "a" with "*" without a built-in function: replace()

s=input("Enter a string:")
new=""
for i in range(len(s)):
    if s[i].lower()=="a":
        new+="*"
    else:
        new+=s[i]
print("New string:", new)
        
        
