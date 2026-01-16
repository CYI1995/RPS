import source 
import numpy as np

d = 64 

U1 = source.RandomUnitary(d)
U2 = source.RandomUnitary(d)

np.save('U1.npy',U1)
np.save('U2.npy',U2)