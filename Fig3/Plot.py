import numpy as np
import matplotlib.pyplot as plt

# --- Global Matplotlib Settings ---
plt.rcParams.update({
    'font.family': 'Times New Roman',
    'font.size': 18,
    'axes.labelsize': 18,
    'legend.fontsize': 14,
    'xtick.labelsize': 18,
    'ytick.labelsize': 18,
    "font.weight": "bold",
    "axes.labelweight": "bold",
    "axes.titleweight": "bold",
    'text.usetex': True,
    'text.latex.preamble': r'\usepackage{times}\usepackage{amsmath,amssymb}',
    'axes.unicode_minus': False,
})

# --- Load Data ---
# Strongly Correlated
slist_sc = np.arange(1, 145)
svl_fullcm_sc = np.load('sc_fullcm.npy')
svl_originalcm_n1_sc = np.load('sc_originalcm_n1.npy')
svl_originalcm_n3_sc = np.load('sc_originalcm_n2.npy')
svl_rotatedcm_n1_sc = np.load('sc_rotatedcm_n1.npy')
svl_rotatedcm_n3_sc = np.load('sc_rotatedcm_n2.npy')

# Free Fermion
slist_ff = np.arange(1, 257)
svl_fullcm_ff = np.load('ff_fullcm.npy')
svl_originalcm_n1_ff = np.load('ff_originalcm_n1.npy')
svl_originalcm_n3_ff = np.load('ff_originalcm_n2.npy')
svl_rotatedcm_n1_ff = np.load('ff_rotatedcm_n1.npy')
svl_rotatedcm_n3_ff = np.load('ff_rotatedcm_n2.npy')

# --- Create Vertical Subplots ---
fig, (ax_top, ax_bottom) = plt.subplots(2, 1, figsize=(8.5, 9), sharex=False)

# Shared y-label
fig.text(0.02, 0.5, r'$\boldsymbol{\mathrm{Rescaled\ singular\ values}}$', 
         va='center', rotation='vertical', fontsize=18, fontweight='bold')

# ----------------------------
# TOP: Free Fermion (now on top!)
# ----------------------------
ax_top.set_title(r'$\boldsymbol{\mathrm{Free\ Fermion}}$')
ax_top.plot(slist_ff, svl_fullcm_ff, label=r'$\boldsymbol{\mathrm{full\ CM}}$')
ax_top.plot(slist_ff, svl_originalcm_n1_ff, '--', label=r'$\boldsymbol{K = 256, \mathrm{original}}$', c='royalblue')
ax_top.plot(slist_ff, svl_rotatedcm_n1_ff, label=r'$\boldsymbol{K = 256, \mathrm{rotated}}$', c='royalblue')
ax_top.plot(slist_ff, svl_originalcm_n3_ff, '--', label=r'$\boldsymbol{K = 512, \mathrm{original}}$', c='orange')
ax_top.plot(slist_ff, svl_rotatedcm_n3_ff, label=r'$\boldsymbol{K = 512, \mathrm{rotated}}$', c='orange')

ax_top.set_yscale('log')
ax_top.set_ylim(1e-8, 1e-2)
ax_top.set_xticks(np.arange(0, 257, 50))
ax_top.set_xticklabels([rf'$\boldsymbol{{{int(x)}}}$' for x in np.arange(0, 257, 50)])
ax_top.legend(loc='lower left')

# ----------------------------
# BOTTOM: Strongly Correlated
# ----------------------------
ax_bottom.set_title(r'$\boldsymbol{\mathrm{Strongly\ Correlated}}$')
ax_bottom.plot(slist_sc, svl_fullcm_sc, label=r'$\boldsymbol{\mathrm{full\ CM}}$')
ax_bottom.plot(slist_sc, svl_originalcm_n1_sc, '--', label=r'$\boldsymbol{K = 144, \mathrm{original}}$', c='royalblue')
ax_bottom.plot(slist_sc, svl_rotatedcm_n1_sc, label=r'$\boldsymbol{K = 144, \mathrm{rotated}}$', c='royalblue')
ax_bottom.plot(slist_sc, svl_originalcm_n3_sc, '--', label=r'$\boldsymbol{K = 288, \mathrm{original}}$', c='orange')
ax_bottom.plot(slist_sc, svl_rotatedcm_n3_sc, label=r'$\boldsymbol{K = 288, \mathrm{rotated}}$', c='orange')

ax_bottom.set_yscale('log')
ax_bottom.set_ylim(1e-8, 1e-2)
ax_bottom.set_xticks(np.arange(0, 145, 30))
ax_bottom.set_xticklabels([rf'$\boldsymbol{{{int(x)}}}$' for x in np.arange(0, 145, 30)])
ax_bottom.set_xlabel(r'$\boldsymbol{\mathrm{Indices}}$')
ax_bottom.legend(loc='lower left')

# Consistent y-ticks for both
yticks = np.logspace(-8, -2, 5)  # e.g., 1e-8, 1e-6, ..., 1e-2
ytick_labels = [r'$\boldsymbol{10^{' + str(int(round(np.log10(y)))) + '}}$' for y in yticks]
ax_top.set_yticks(yticks)
ax_top.set_yticklabels(ytick_labels)
ax_bottom.set_yticks(yticks)
ax_bottom.set_yticklabels(ytick_labels)

# Final layout adjustment
plt.tight_layout(rect=[0.08, 0.04, 1, 0.96])
plt.savefig('FIG_combined_vertical.pdf', bbox_inches='tight', pad_inches=0.02, dpi=600)
plt.show()