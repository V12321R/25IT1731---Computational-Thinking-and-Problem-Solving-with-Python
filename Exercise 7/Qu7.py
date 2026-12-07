#Question 7

def sort_studentname():
    f=open("student.txt","r")
    names=f.readlines()
    f.close()

    names.sort()

    f=open("sortstudent.txt","w")
    f.writelines(names)
    f.close()

    print("Names sorted successfully")

sort_studentname()
