even=0
odd=0
positive=0
negative=0
total=0

while True:
    ch=input("Wish to proceed? (Y/N):")
    if ch.lower()=="n":
        break
    num=int(input("Enter a number: "))
    total+=1

    if num%2==0:
        even+=1
    else:
        odd+=1

    if num>0:
        positive+=1
    elif num<0:
        negative+=1

print("Number of even values:",even)
print("Number of odd values:",odd)
print("Number of positive values:",positive)
print("Number of negative values:",negative)
print("Total number of values entered:",total)
