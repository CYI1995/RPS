import numpy  as np
import scipy
import math
from scipy import linalg
import matplotlib
from matplotlib import pyplot as plt
import source as mycode

def compute_T(rho,Ps,d):
    rho_tensor = rho.reshape((d, d, d, d))
    
    T_block = np.einsum('abcd, ica, jdb -> ij', rho_tensor, Ps, Ps, optimize=True)
    
    return T_block

d = 64
full_basis = np.load('Pauli_basis.npy')
U1 = np.load('U1.npy')
U2 = np.load('U2.npy')


GS = np.zeros(d*d)
r = 4
for i in range(r):
    GS[i*(d+1)] = 1/math.sqrt(r)

rho = np.outer(GS,GS.conj())
T = compute_T(rho, full_basis, d)
np.save('Full_CM.npy',T)

GS = (np.kron(U1,U2)) @ GS
rho = np.outer(GS,GS.conj())
T = compute_T(rho, full_basis, d)
np.save('FullRotated_CM.npy',T)








