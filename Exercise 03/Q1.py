#converts the value of distance from kilometers to both miles and meters
# [return]

def convert_units(value, unit):
    if unit.lower()=="miles":
        miles=value*0.621
        return miles 
    elif unit.lower()=="metres":
        metres=value*1000
        return metres 

val=int(input("Enter distance in kilometres:"))
u=input("Enter a unit - Either miles or metres to convert to:")
print(convert_units(val,u), u.lower())
