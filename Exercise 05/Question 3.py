#Question 3

L=[]
for i in range(10):
    e=int(input("Enter an integer:"))
    L.append(e)

small=L[0]
large=L[0]

print("Created list:",L)
for i in range(len(L)):
    if L[i]>large:
        large=L[i]
    
for i in range(len(L)):
    if L[i]<small:
        small=L[i]
    

print("Smallest element:",small)
print("Largest element:",large)

c=0
check=int(input("Enter an element to search for in the list:"))
for i in range(len(L)):
    if check==L[i]:
        c=i
if c>0:
    print("Element contained in list at",c)
else:
    print("Not contained in list")
    
