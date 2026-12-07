#Question 7
#To read a sentence and find the number of words and the longest word

s=input("Enter a string of choice:")
num=s.split()

print("The number of words in this sentence is:", len(num))

long=num[0]

for i in range(len(num)):
    if len(num[i])>len(long):
        long=num[i]

print("Longest word of the sentence:", long)