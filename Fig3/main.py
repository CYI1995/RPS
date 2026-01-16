import numpy as np
import matplotlib.pyplot as plt

# Load your matrices once
T = np.load('Full_CM.npy')      # shape (4096, 4096)
RT = np.load('FullRotated_CM.npy')  # not used in the loop?

d = 64
D = d * d  # 4096

chi = 256
X_axis = np.arange(1, chi+1)  # [1,2,...,16]
svl_RT = np.linalg.svdvals(T)

plt.figure()
plt.plot(X_axis,svl_RT[:chi],label = 'Full CM')

np.save('ff_fullcm.npy',svl_RT[:chi]/len(T[0]))

N = 3

# Fix the seed for reproducibility
rng = np.random.default_rng(42)

for n in range(N):

    K_total = int(chi * (n + 1))          # number of 1s including the fixed one at 0
    K_random = K_total - 1                # because we always include index 0
    
    # Always include index 0, plus K_random others from 1 to D-1
    available = np.arange(1, D)
    random_positions = rng.choice(available, size=K_random, replace=False)
    selected_indices = np.concatenate([[0], random_positions])  # shape (K_total,)
    
    # Extract the submatrix of T corresponding to selected rows/columns
    T_sub = T[np.ix_(selected_indices, selected_indices)]  # shape (K_total, K_total)
    
    # Compute singular values of the small submatrix
    svd_temp = np.linalg.svdvals(T_sub)
    
    # Plot the top 16 singular values
    np.save(f'ff_originalcm_n{(n+1)}.npy', svd_temp[:chi]/K_total)
    plt.scatter(X_axis, svd_temp[:chi], marker = 'o', label=f'Original, K={K_total}')



for n in range(N):

    K_total = int(chi * (n + 1))          # number of 1s including the fixed one at 0
    K_random = K_total - 1                # because we always include index 0
    
    # Always include index 0, plus K_random others from 1 to D-1
    available = np.arange(1, D)
    random_positions = rng.choice(available, size=K_random, replace=False)
    selected_indices = np.concatenate([[0], random_positions])  # shape (K_total,)
    
    # Extract the submatrix of T corresponding to selected rows/columns
    T_sub = RT[np.ix_(selected_indices, selected_indices)]  # shape (K_total, K_total)
    
    # Compute singular values of the small submatrix
    svd_temp = np.linalg.svdvals(T_sub)

    np.save(f'ff_rotatedcm_n{(n+1)}.npy', svd_temp[:chi]/K_total)
    # Plot the top 16 singular values
    plt.plot(X_axis, svd_temp[:chi], marker = '^', label=f'Rotated, K={K_total}')

plt.legend()
plt.xlabel('Singular value index')
plt.ylabel('Singular value')
plt.yscale('log')
plt.title('Top 16 singular values of projected submatrices')
plt.show()