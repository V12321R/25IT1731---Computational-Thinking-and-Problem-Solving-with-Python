#Question 10

positive=["excellent","good","great","fast","easy","happy"]
negative=["bad","poor","slow","expensive","disappointing","worst"]

pos=0
neg=0
neu=0

f=open("reviews.txt","r")
f2=open("sentiment_report.txt","w")

for line in f:
    words=line.lower().split()

    pc=0
    nc=0

    for word in words:
        word=word.strip(".,!?;:")
        if word in positive:
            pc+=1
        elif word in negative:
            nc+=1

    if pc>nc:
        result="Positive"
        pos+=1
    elif nc>pc:
        result="Negative"
        neg+=1
    else:
        result="Neutral"
        neu+=1

    output=line.strip()+" - "+result
    print(output)
    f2.write(output+"\n")

f.close()

print("\nPositive Reviews:",pos)
print("Negative Reviews:",neg)
print("Neutral Reviews:",neu)

f2.write("\nPositive Reviews: "+str(pos))
f2.write("\nNegative Reviews: "+str(neg))
f2.write("\nNeutral Reviews: "+str(neu))

f2.close()
