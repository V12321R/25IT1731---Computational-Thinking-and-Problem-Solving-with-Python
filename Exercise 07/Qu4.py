#Question 4

f=open("t1.txt","r+")

f.seek(0,2)
f.write("\nHello Python123")

f.seek(0)
data=f.read()

upper=0
lower=0
digits=0

for ch in data:
    if ch.isupper():
        upper+=1
    elif ch.islower():
        lower+=1
    elif ch.isdigit():
        digits+=1

print("Contents:",data)
print("Uppercase:",upper)
print("Lowercase:",lower)
print("Digits:",digits)

f.close()
