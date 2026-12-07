#Question 9
#Creating a nested tuple from a single tuple

n=int(input("Enter number of elements to be added to the tuple:"))
t=()
for i in range(n):
    e=int(input("Enter number:"))
    t+=(e,)
print("The tuple created:", t)

#then we create the two tuples, to separate them into odd and even tupleds
e=()
o=()

for i in range(len(t)):
    if i%2==0:
        e+=(t[i],)
    else:
        o+=(t[i],)
t=(e,o)
print("Tuple:", t)
