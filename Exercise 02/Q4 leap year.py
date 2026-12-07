#Program to compute whether the given year is a leap year or not

#first, input the year:
year=int(input("Enter a year of your choice:"))

'''to determine whether it is a leap year:
- check if it is divisible by 4
- unless it's a century year in which case we check if it is divisible by 400'''

x=year
c=0
for i in range(0,2):
    if x%10==0:
        c+=1
        x=x//10
if c==2:
    if year%400==0:
        print("It is a Leap year")
    else:
        print("Not a Leap year")
else:
    if year%4==0:
        print("It is a Leap year")
    else:
        print("Not a Leap year")
