#Q2:

import numpy as np

#given:

calories = np.array([ 
    [250, 300, 280, 350], 
    [180, 220, 200, 240], 
    [400, 380, 420, 450], 
    [150, 170, 160, 190], 
    [320, 340, 310, 360] 
])

#a:
print("Dimensions:", calories.ndim)
print("Shape and size:", calories.shape, "and", calories.size)
print("Data Type:", calories.dtype)

#b:
print("The calorie values of the third member across all sessions:", calories[2, :])
print("Values recorded during the first two sessions for all members:\n", calories[:, :2])

#c:
print("Total calories burnt by each member:", np.sum(calories, axis=1))

#d:
print("Member who burnt the maximum total calories:",np.argmax(np.sum(calories, axis=1)))
print("Member who burnt the minimum total calories:",np.argmin(np.sum(calories, axis=1)))

#e:
print("Total calories burnt by all:", np.sum(calories))
print("Session with highest total:", np.argmax(np.sum(calories, axis=0))+1)

#f:
print("Records of members whose total calories exceeded 1200:", calories[np.sum(calories,axis=1)>1200])

#g:
print("Workout session with higest calorie expenditure:", np.max(calories))
pos=np.unravel_index(np.argmax(calories), calories.shape)
print("Member index:", pos[0])
