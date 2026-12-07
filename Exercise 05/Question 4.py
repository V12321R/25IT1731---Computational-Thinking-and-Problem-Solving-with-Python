#Question 4
#Python program using list comprehension


#a:
L1=[]
L2=[]
for i in range(1,51):
    L1.append(i)
    if i%2==0:
        L2.append(i)
print("L1:",L1)
print("L2:",L2)

#b:
prices = [250, 799, 1200, 450, 999, 1500, 350, 2000]

above_1000rs=[]
discount=[]
for i in prices:
    if i>1000:
        above_1000rs.append(i)
    discount.append(i*0.90)

print("Prices about 100:",above_1000rs)
print("Discounted prices:",discount)


    
