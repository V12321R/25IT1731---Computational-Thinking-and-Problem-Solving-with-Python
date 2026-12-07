#Question 3

f1=open("code.txt","r")
f2=open("recordcode.txt","w")
for line in f1:
    if not line.lstrip().startswith("#"):
        f2.write(line)
f1.close()
f2.close()
print("File copied successfully")
