#Question 10
#A python program that reads a social media post and displays al the hastags present in it

s=input("Enter social media post caption:")
s=s.split()
for i in s:
    if i.startswith("#"):
        print(i, end=" ")
