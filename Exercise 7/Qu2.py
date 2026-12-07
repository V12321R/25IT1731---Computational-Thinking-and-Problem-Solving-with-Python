#Question 2

def assignment_analyser(filename):
    f=open(filename,"r")
    data=f.read()
    characters=len(data)
    words=len(data.split())
    lines=len(data.splitlines())
    f.close()
    return characters,words,lines

c,w,l=assignment_analyser("assignment.txt")

print("Characters:",c)
print("Words:",w)
print("Lines:",l)
