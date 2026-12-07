#program to print all the prime numbers between 1 and 500

for num in range(2,501):
    c=0
    for i in range(1,num+1):
        if num%i==0:
            c+=1
    if c==2:
        print(num)
