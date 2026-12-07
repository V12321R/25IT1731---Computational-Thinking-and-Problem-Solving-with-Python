#Q5

import numpy as np

#given:
consumption = np.array([ 
    [12, 15, 14, 18], 
    [20, 22, 19, 25], 
    [8, 10, 9, 11], 
    [25, 28, 30, 27], 
    [15, 17, 16, 19] 
])


#a:
print("Dimensions:", consumption.ndim)
print("Shape and size:", consumption.shape, "and", consumption.size)
print("Data type:", consumption.dtype)

#b:
print("Records of 4th household:", consumption[3, :])
print("Readings on the first two days of all households:\n", consumption[:, :3])

#c:
new_household=np.array([18, 20, 22, 24])
new=np.vstack((consumption, new_household))
print("New array:", new)

#d:
new_day=np.array([16, 24, 12, 32, 20, 26])
final_new=np.column_stack((new, new_day))
print("New array with days:", final_new)

#e:
delarr=np.delete(consumption, 2, axis=0)
print("After removing third household:", delarr)

#f:
print("Households whose consuption on any day>25:", consumption[np.any(consumption>25, axis=1)])


#g:
values=np.array([10, 20, 30])
print("Household matching values:", np.where(np.any(np.isin(consumption,values),axis=1))[0])
