#Question 7:

products = {"Laptop": 55000, "Mouse": 700, "Keyboard": 1500, "Monitor": 12000,
"Webcam": 2500}

#a:
print("Ascending by name:",dict(sorted(products.items())))

#b:
print("Descending by name:",dict(sorted(products.items(),reverse=True)))

#c:
print("Ascending by price:",dict(sorted(products.items(),key=lambda x:x[1])))

#d:
print("Descending by price:",dict(sorted(products.items(),key=lambda x:x[1],reverse=True)))

#e:

exp=max(products, key=products.get)
least=min(products,key=products.get)

print("Most expensive:",exp)
print("Least expensive:",least)