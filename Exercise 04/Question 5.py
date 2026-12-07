#Question 5
#To check the strength of a given password

passwd=input("Enter the password:")

up=low=dig=sp=0

for i in passwd:
    if i.isupper():
        up+=1
    elif i.islower():
        low+=1
    elif i.isdigit():
        dig+=1
    else:
        sp+=1

if len(passwd)>=8 and up>0 and low>0 and dig>0 and sp>0:
    print("Strong password")
else:
    print("Weak password")
