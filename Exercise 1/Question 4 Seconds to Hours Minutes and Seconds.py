#Python program to convert a given duration in seconds into hours, minutes and seconds

secs=int(input("Enter the given duration in seconds:"))

#now to convert the given seconds into hours:
hrs=secs//3600

#convert the remaining seconds into minutes
secs%=3600

mins=secs//60

#now the remaining seconds are:

secs%=60

print("Hours:",hrs)
print("Minutes:",mins)
print("Seconds:",secs)
