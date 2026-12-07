#Question 9

f=open("secret.txt","r")
data=f.read()
f.close()

reverse=data[::-1]

f=open("decoded.txt","w")
f.write(reverse)
f.close()

f=open("decoded.txt","r")
print(f.read())
f.close()
