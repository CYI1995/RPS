import numpy as np
import math
from matplotlib import pyplot as plt
import source as mycode

# ... (保留 compute_T 和 generate_error_matrix 定义) ...
def compute_T(rho,Ps,d):
    rho_tensor = rho.reshape((d, d, d, d))
    
    T_block = np.einsum('abcd, ica, jdb -> ij', rho_tensor, Ps, Ps, optimize=True)
    
    return T_block

def generate_error_matrix(D, M):
    scale = 1.0 / np.sqrt(4*M)
    
    E = np.random.normal(0, scale, size=(D, D))
        
    return E
# 基础参数
d = 64
D_total = d * d
r = 3
M_shots = 10000 

# 构造态
psi = np.zeros(D_total)
for i in range(r):
    psi[i*(d+1)] = 1/math.sqrt(r) 
U1 = mycode.RandomUnitary(d)
U2 = mycode.RandomUnitary(d)
psi = np.kron(U1, U2) @ psi
rho = np.outer(psi, psi.conj())

# 加载 Pauli 基底
Ps = np.load('Pauli_basis.npy') 

L_list = [40, 80, 120, 160]

# 打印表头
header = f"{'L':<6} | {'Orig_9th':<10} | {'Noisy_9th':<10} | {'Noise_Max':<10} | {'L/120':<8}"
print(header)
print("-" * len(header))

results = []
Batch = 50

for L in L_list:
    # 随机采样

    l_over_12 = math.sqrt(L/M_shots)
    v_orig = 0
    v_noisy = 0
    v10_noisy = 0

    for runs in range(Batch):
        sample_indices = np.random.choice(np.arange(1, len(Ps)), L, replace=False)
        current_basis = [Ps[0]] + [Ps[i] for i in sample_indices]
        
        # 1. 计算原始 T 矩阵
        T = compute_T(rho, current_basis, d)
        s_orig = np.linalg.svdvals(T)
        
        # 2. 生成纯噪声矩阵并计算其最大奇异值
        # 噪声矩阵维度为 (L+1) x (L+1)
        NoiseT = generate_error_matrix(L + 1, M_shots)
        s_noise_only = np.linalg.svdvals(NoiseT)
        max_noise_sv = s_noise_only[0]
        
        # 3. 计算叠加后的矩阵
        s_noisy = np.linalg.svdvals(T + NoiseT)
        
        # 提取第 9 个本征值
        v_orig += s_orig[8] if len(s_orig) >= 9 else 0
        v_noisy += s_noisy[8] if len(s_noisy) >= 9 else 0
        v10_noisy += s_noisy[9] if len(s_noisy) >= 9 else 0
    
    v_orig /= Batch 
    v_noisy /= Batch 
    v10_noisy /= Batch
    
    print(f"{L:<6} | {v_orig:<10.4f} | {v_noisy:<10.4f} | {max_noise_sv:<10.4f} | {l_over_12:<8.4f}")
    results.append((L, v_orig, v_noisy, v10_noisy, max_noise_sv, l_over_12))

# 绘图对比
L_vals, orig_vals, noisy_vals, noisy_vals10, noise_max_vals, l12_vals = zip(*results)

print(L_vals)

np.save('Ldata.npy',L_vals)
np.save('Original9thM4.npy',orig_vals)
np.save('Noisy9thM4.npy',noisy_vals)
np.save('Noisy10thM4.npy',noisy_vals10)
np.save('ThresholdM4.npy',l12_vals)

# plt.figure(figsize=(10, 6))
# plt.plot(L_vals, orig_vals, 'o-', label='Original 9th SV')
# plt.plot(L_vals, noisy_vals, 's--', label='Original+Noise 9th SV')
# plt.plot(L_vals, noisy_vals10, 's--', label='Original+Noise 10th SV')
# # plt.plot(L_vals, noise_max_vals, 'r-o', label='Max SV of Noise Matrix')
# plt.plot(L_vals, l12_vals, 'b--', label='2 sqrt(L/M)')
# plt.xlabel('Number of Pauli Samples (L)')
# plt.ylabel('Value')
# plt.title(f'Noise Scaling vs L (M={M_shots} shots)')
# plt.legend()
# plt.grid(True, linestyle=':')
# plt.show()