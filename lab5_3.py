import numpy as np
import csv

x = np.random.random(10**6)
y = np.random.random(10**6)

data = np.column_stack((x,y))
np.savetxt('data.csv', data, delimiter=',')