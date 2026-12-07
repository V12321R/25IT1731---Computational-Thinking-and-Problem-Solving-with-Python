#A firm awards festival bonuses to its staff

#input the salary of the worker:
sal=int(input("Enter your salary:"))

#next, input whether they are male or female:
gen=input("Enter your gender: Male/Female -")

#apply the bonuses:
if gen.lower()=="male":
    sal+=sal*0.06
elif gen.lower()=="female":
    sal+=sal*0.12

#check for whether their salary is salary<12,000 and apply the additional bonus:
if sal<12000:
    sal+=sal*0.03

print("Your final salary after applying bonus:",sal)
