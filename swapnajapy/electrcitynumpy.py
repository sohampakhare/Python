import numpy as np

consumption=np.array([
    [2.4,3.2,2.1,1.4],
    [2.5,5.6,3.5,2.8],
    [3.0,3.9,3.7,5.8]
])
#avrage consumption
print("avrage consumption",np.mean(consumption))
print("consumption varation: ",np.std(consumption))

#
print("pean consumption: ",np.max(consumption))
print("peak hour: ",np.argmax(consumption))