#Question 5

import keyword

f=open("code.txt","r")
data=f.read()
f.close()

words=data.split()

print("Python Keywords:")

for word in words:
    word=word.strip("()[]{}:,.\"' ")
    if keyword.iskeyword(word):
        print(word)
