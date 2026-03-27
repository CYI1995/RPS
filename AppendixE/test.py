import numpy as np
import matplotlib.pyplot as plt

# --- Unified rcParams Configuration ---
plt.rcParams.update({
    'text.usetex': True,
    'text.latex.preamble': r'\usepackage{times}\usepackage{amsmath,amssymb}\usepackage{bm}',
    'font.family': 'serif',
    'font.serif': ['Times New Roman'],
    'font.size': 18,
    'axes.unicode_minus': False,
})

# --- Load/Generate Data ---
# Ensure Ldata_list length matches Y data length
Ldata_list = np.array([40, 80, 120, 160])


Y1_list = np.load('Original9thM4.npy')
Y2_list = np.load('Noisy9thM4.npy')
Y4_list = np.load('ThresholdM4.npy')


plt.plot(Ldata_list, Y1_list, label=r'$\bm{\sigma_9(\mathrm{G}_{\mathcal{S}})}$', c='royalblue', marker='o')
plt.plot(Ldata_list, Y2_list, label=r'$\bm{\sigma_9(\mathrm{G}^{\prime}_{\mathcal{S}})}$', c='orange', marker='s')
plt.plot(Ldata_list, Ldata_list/500, label=r'$\bm{\sigma_{10}(\mathrm{G}^{\prime}_{\mathcal{S}})}$', c='red', marker='d')
plt.plot(Ldata_list, Y4_list, label=r'$\bm{2\sqrt{K/M}}$', c='green', linestyle='--')
plt.loglog()
plt.legend()
plt.show()
