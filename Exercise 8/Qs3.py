#Q3

import numpy as np

#given:
aqi = np.array([ 
    [85, 92, 110, 95, 105], 
    [120, 135, 128, 140, 132], 
    [65, 70, 75, 68, 72], 
    [155, 160, 148, 170, 165] 
])

#a:
print("Dimensions:", aqi.ndim)
print("Shape and size:", aqi.shape, "and", aqi.size)

#b:
print("AQI readings of second station:", aqi[1, :])
print("AQI readings on the fourth day of all stations:", aqi[:, 3])

#c:
print("All AQI readings greater than 150:", aqi[aqi>150])

#d:
print("Row and column positions greater than 150:", np.argwhere(aqi>150))

#e:
print(aqi[np.any(aqi>150,axis=1)])

#f:
max_aqi=np.max(aqi)
ind=np.unravel_index(np.argmax(aqi),aqi.shape)[0]
print("Station with maximum individual AQI:", max_aqi)
print("Station index:", ind)
print("Complete five-day record:", aqi[ind])

#g:
print("Number of days with AQI>100:",np.sum(aqi>100,axis=1))

