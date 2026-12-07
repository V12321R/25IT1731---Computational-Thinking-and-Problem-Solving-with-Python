#Question 8

def Find_all(filename):
    f=open(filename,"r")
    data=f.read()
    f.close()

    words=data.split()
    frequency={}

    for word in words:
        word=word.lower().strip(".,!?;:")
        if word in frequency:
            frequency[word]+=1
        else:
            frequency[word]=1

    return frequency

print(Find_all("ebook.txt"))
