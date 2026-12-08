#colam : patient1 patient2 and patient3
#row three illustrative timing reading of heart rate
import numpy as np

heart_rayte=np.array([
    [72,80,85],
    [76,72,84],
    [82,85,90]
])

#avrage heart rate of each patient
print(heart_rayte.mean(axis=0))

#higeht hart rate for each patient
print(heart_rayte.max(axis=0))

#reaind above thresold 80
print(heart_rayte>80)