#Question 5:
branch1={"Rice":20,"Sugar":15,"Oil":10} 
branch2 = {"Rice": 12, "Sugar": 8, "Wheat": 18}

Branch=branch1.copy()
for i in branch2:
    if i in Branch:
        Branch[i]+=branch2[i]
    else:
        Branch[i]=branch2[i]


for i in Branch:
    print(i, ":", Branch[i])
