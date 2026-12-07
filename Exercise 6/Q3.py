#Question 3:

books = {"Python": 450, "Java": 500, "C": 300}

#a:
books["C++"]=400
print(books)

#b:
books["Python"]=480

#c:
books.pop("C")

#d:
c=0
flag=True
for i in books:
    c+=1
    if i=="Java":
        flag=False
    else:
        continue

print("Number of books:",c)
if flag:
    print("Java not present")
else:
    print("Java is present")

#e:
books.update({"SQL":350})

#f:
copy=books.copy()
print(copy)
copy.clear()
print(copy)
