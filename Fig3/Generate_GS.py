import numpy as np
import math
import scipy
from matplotlib import pyplot as plt
import random

import scipy.linalg
import source as mycode
import statistics
import cmath

def h(eps,k_temp,t):

    return eps*math.cos(k_temp*t)

def JordanWigner_ci(i, num):
    dim = 2**num
    X = mycode.SingleX(i, num)
    Z = mycode.SingleZ(i, num)
    Y = -1j * X @ Z
    Product_Z = np.eye(dim)
    for j in range(i):
        Product_Z = Product_Z @ mycode.SingleZ(j, num)
    sigma_minus = (X - 1j * Y) / 2
    return Product_Z @ sigma_minus



def JordanWigner_ni(i,num):

    dim = 2**num 

    return 0.5*(np.identity(dim) - mycode.SingleZ(i,num))


num_sites = 12
dim = 2**num_sites

t = 1
U = 6

# Or more compactly using list of operators
c_list = [JordanWigner_ci(i, num_sites) for i in range(num_sites)]

ham_kinetic = np.zeros((dim, dim), dtype=complex)
for i in range(num_sites-1):
    j = (i + 1)
    ham_kinetic -= t * (c_list[i].conj().T @ c_list[j] + c_list[j].conj().T @ c_list[i])

ham_interaction = np.zeros((dim, dim), dtype=complex)
for i in range(num_sites):
    j = (i + 1) % num_sites
    ni = JordanWigner_ni(i, num_sites)
    nj = JordanWigner_ni(j, num_sites)
    ham_interaction += U * (ni @ nj)  # nearest-neighbor density-density interaction

ham = ham_kinetic 


eig,vec = np.linalg.eig(ham)
idx_gs = np.argsort(eig)[0]
vec_gs = vec[:,idx_gs]

d = 64
rho_full = np.outer(vec_gs,vec_gs.conj())
rho_reshaped = rho_full.reshape(d,d,d,d)  # shape (64,64,64,64)

# Partial trace over subsystem B: sum over dim_B indices
# This contracts the second and fourth axes
rdm_A = np.einsum('iBjB->ij', rho_reshaped)   # shape (64, 64)

np.save('ham_U6.npy',ham)
np.save('GS_U6.npy',vec_gs)
np.save('RDM_GS_U6.npy',rdm_A)




