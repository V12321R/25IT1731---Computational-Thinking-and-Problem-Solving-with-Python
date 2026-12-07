#Counting the number of vowels from a sentence:

s=input("Enter a sentence:")
c=0
for i in s:
    if i in 'aeiouAEIOU':
        c+=1
print("The number of vowels in this sentence:",c)
