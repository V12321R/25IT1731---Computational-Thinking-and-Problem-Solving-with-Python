#Question 6

def display_words():
    f=open("ebook.txt","r")
    data=f.read()
    f.close()

    words=data.split()
    result=[]

    for word in words:
        if len(word)<4:
            result.append(word)

    return result

print(display_words())
