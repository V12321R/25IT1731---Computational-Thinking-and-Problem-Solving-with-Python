#total, average, max, min using a function called statistics

def statistics(*numbers):
    total=0
    avg=0
    c=0
    for i in numbers:
        total+=i
        c+=1
    avg=total/c
    minq=numbers[0]
    maxq=numbers[0]
    for i in numbers:
        if i<minq:
            minq=i
        if i>maxq:
            maxq=i
    return total, avg, maxq, minq

L=[]
while True:
    e=int(input("Enter element:"))
    L.append(e)
    q=input("Continue? Y/N:")
    if q.lower()=="n":
        break
print(statistics(*L))
        
    
