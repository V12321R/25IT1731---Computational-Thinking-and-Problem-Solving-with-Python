#Electrical engineering lab analyzing an AC circuit
V=8+6j
I=3-4j


#to compute the sum
sumVI=V+I
print("The sum of V and I:",sumVI)

#to compute the difference
diffVI=V-I
print("The difference of V and I:", diffVI)

#to compute the product
prodVI=V*I
print("The product of V and I:",prodVI)

#we use abs() to find the magnitude of V and I (built-in function, not from math moduele)

magV=abs(V)
magI=abs(I)

print("Magnitude of V:", magV, "\n Magnitude of I:",magI)

"""to find the real and imaginary parts of V and I
we use x.real and x.imag where x in this case is V and I"""

realV=V.real
imgV=V.imag

print("Real part of V:",realV, "\n Imaginary part of V:", imgV)
