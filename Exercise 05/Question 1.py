PROGRAM:
#Question 1
#List operations on numbers between 1 and 20 divisible by 2 or 3

L=[]
for i in range(1,21):
    if i%2==0 or i%3==0:
        L.append(i)

#a:
print("a) Complete list:",L)

#b:
print("b) First element:",L[0])
print("   Last element:",L[-1])

#c:
print("c) First three elements:",L[:3])

#d:
n=int(input("d) Enter a number to check:"))
if n in L:
    print("   Yes, it is present in the list")
else:
    print("   Not present in the list")

#e:
n=int(input("e) Enter a number to find its position:"))
if n in L:
    print("   Position (index):",L.index(n))
else:
    print("   Number not present in the list")

#f:
L.append(18)
print("f) After adding 18:",L)

#g:
L.insert(1,12)
print("g) After inserting 12 at the second position:",L)

#h:
print("h) Number of times 12 occurs:",L.count(12))

#i:
L.remove(12)
print("i) After removing one 12:",L)

#j:
r=L.pop()
print("j) Removed element:",r)
print("   List now:",L)

#k:
L.reverse()
print("k) Reversed list:",L)

#l:
L.sort()
print("l) Ascending order:",L)

#m:
print("m) Descending order:",L[::-1])

#n:
print("n) Smallest value:",min(L))

#o:
print("o) Largest value:",max(L))

#p:
print("p) Total of all elements:",sum(L))

#q:
print("q) Average of the elements:",round(sum(L)/len(L),2))

#r:
print("r) Total number of elements:",len(L))

