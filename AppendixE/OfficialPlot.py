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
Ldata_list = np.load('Ldata.npy')

Y1_list = np.load('Original9thM4.npy')
Y2_list = np.load('Noisy9thM4.npy')
Y3_list = np.load('Noisy10thM4.npy')
Y4_list = np.load('ThresholdM4.npy')

Z1_list = np.load('Original9thM1.npy')
Z2_list = np.load('Noisy9thM1.npy')
Z3_list = np.load('Noisy10thM1.npy')
Z4_list = np.load('ThresholdM1.npy')

# --- Plotting ---
# Control the overall figure size here
# Change this line:
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.0, 9.8), 
                               gridspec_kw={'hspace': 0.1}, 
                               layout='constrained') # Add this!

# --- Setup for ax1 ---
ax1.set_title(r'$\bm{M = 10000}$')
#ax1.set_xlabel(r'$\bm{K}$')
ax1.set_ylabel(r'Singular Values')

ax1.plot(Ldata_list, Y1_list, label=r'$\bm{\sigma_9(\mathrm{G}_{\mathcal{S}})}$', c='royalblue', marker='o')
ax1.plot(Ldata_list, Y2_list, label=r'$\bm{\sigma_9(\mathrm{G}^{\prime}_{\mathcal{S}})}$', c='orange', marker='s')
ax1.plot(Ldata_list, Y3_list, label=r'$\bm{\sigma_{10}(\mathrm{G}^{\prime}_{\mathcal{S}})}$', c='red', marker='d')
ax1.plot(Ldata_list, Y4_list, label=r'$\bm{\sqrt{K/M}}$', c='green', linestyle='--')

ax1.legend(loc='upper left', fontsize=12)
ax1.set_xticks(Ldata_list)
ax1.set_xticklabels([rf'$\bm{{{int(x)}}}$' for x in Ldata_list])
yticks = np.arange(0, 0.61, 0.1)
ax1.set_yticks(yticks)
ax1.set_yticklabels([rf'$\bm{{{val:.1f}}}$' for val in yticks])


# --- Setup for ax2 ---
ax2.set_title(r'$\bm{M = 2500}$')
ax2.set_xlabel(r'$\bm{K}$')
ax2.set_ylabel(r'Singular Values')

ax2.plot(Ldata_list, Z1_list, label=r'$\bm{\sigma_9(\mathrm{G}_{\mathcal{S}})}$', c='royalblue', marker='o')
ax2.plot(Ldata_list, Z2_list, label=r'$\bm{\sigma_9(\mathrm{G}^{\prime}_{\mathcal{S}})}$', c='orange', marker='s')
ax2.plot(Ldata_list, Z3_list, label=r'$\bm{\sigma_{10}(\mathrm{G}^{\prime}_{\mathcal{S}})}$', c='red', marker='d')
ax2.plot(Ldata_list, Z4_list, label=r'$\bm{\sqrt{K/M}}$', c='green', linestyle='--')

ax2.legend(loc='upper left', fontsize=12)
ax2.set_xticks(Ldata_list)
ax2.set_xticklabels([rf'$\bm{{{int(x)}}}$' for x in Ldata_list])
yticks = np.arange(0, 0.61, 0.1)
ax2.set_yticks(yticks)
ax2.set_yticklabels([rf'$\bm{{{val:.1f}}}$' for val in yticks])


# Adjust layout to prevent overlap

plt.savefig('Scaling1.pdf', bbox_inches='tight', dpi=600)
# print("File saved as Scaling1.pdf")
plt.show()