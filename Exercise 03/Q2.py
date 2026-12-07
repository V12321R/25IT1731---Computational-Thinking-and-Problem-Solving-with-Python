#calculate_bill to calculate an electricity bill

def calculate_bill(units, rate=8):
    energy=units*rate
    if units>300:
        energy+=energy*0.10
    final=50+energy
    print("Final amount:", final)
units=int(input("Enter the units:"))
rate=int(input("Enter the rate:"))
q=int(input("Apply rate? 1. Yes 2. No"))
if q==1:
    calculate_bill(units, rate)
elif q==2:
    calculate_bill(units)
