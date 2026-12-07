#Question 9
#To only accept documents with the following file types: .pdf, .txt, .docx

s=input("Enter the file name with extension:")
li=0
for i in range(0,len(s)):
    if s[i]==".":
        li=i
s=s[li:]    
if s==".pdf" or s==".txt" or s==".docx":
    print("Valid extension")
else:
    print("Invalid extension")
