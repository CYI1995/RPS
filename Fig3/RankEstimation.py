import numpy  as np
import scipy
import math
from scipy import linalg
import matplotlib
from matplotlib import pyplot as plt
import source as mycode

M = np.load('RandomT.npy')
U, S, V = np.linalg.svd(M)
print(S)