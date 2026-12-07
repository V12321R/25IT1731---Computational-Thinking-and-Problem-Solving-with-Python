#hospital's neonatal unit records a newborn baby's body temperature
celsius=float(input("Enter the newborn baby's temperature in celsius units:"))

#to convert celcious to fahrenheit
fahrenheit=(celsius*9/5)+32
#to convert celsius to kelvin
kelvin=celsius+273.15

#display the outputs (the baby's temperature in fahrenheit and kelvin)
print("The newborn baby's temperature in fahrenheit (F) is:",fahrenheit)
print("The newborn baby's temperature in Kelvin (K) is:", kelvin)

