#Question 6:

review = "good product good quality excellent product good quality"
cat=review.lower().split()

rev={}
for i in cat:
    count=cat.count(i)
    if i not in rev:
        rev[i]=count

print(rev)

print("Occurring more than once")

for i in rev:
    if rev[i]>1:
        print(i, ":", rev[i])
