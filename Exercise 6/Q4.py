#Question 4:
songs = ["Shape of You", "Believer", "Perfect", "Memories"]
duration = [4.2, 3.4, 4.4, 3.1]

#a:
ed=dict(zip(songs,duration))
print(ed)

#b:
for i in ed:
    print(i, ":", ed[i])

#c:
longest=max(ed,key=ed.get)
print("Longest song:", longest)

#d:
print("Songs shorter than four minutes:")
for i in ed:
    if ed[i]<4:
        print(i, ":", ed[i])

#e:
print("Total duration:", round(sum(ed.values()),2), "minutes")