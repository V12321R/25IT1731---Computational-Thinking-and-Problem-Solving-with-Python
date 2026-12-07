
#checking for armstrong number after counting the number of digits:

def count(n):
    c=0
    while n>0:
        n//=10
        c+=1
    return c

def is_armstrong(n):
    x=n
    arm=0
    d=count(n)
    for i in range(0,d):
        a=n%10
        arm+=a**d
        n//=10
    if arm==x:
        print("Armstrong")
    else:
        print("Not armstrong")

n=int(input("Enter number:"))
is_armstrong(n)
