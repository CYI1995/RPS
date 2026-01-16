import numpy  as np
import scipy
import math
from scipy import linalg
import source as mycode
import matplotlib.pyplot as plt


plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 14
plt.rcParams['axes.unicode_minus'] = False

plt.rcParams['text.usetex'] = True                        
plt.rcParams['text.latex.preamble'] = r'''

'''
plt.rcParams.update({
    'font.family': 'Times New Roman',
    'font.size': 18,               # 全局默认
    'axes.labelsize': 18,          # 只放大坐标轴标签 ← 你现在最想要的
    'legend.fontsize': 14,         # 强制图例保持 14
    'xtick.labelsize': 18,
    'ytick.labelsize': 18,
    "font.weight": "bold",           # 普通文本默认粗体
    "axes.labelweight": "bold",      # xlabel/ylabel 粗体
    "axes.titleweight": "bold",      # title 粗体
    'text.usetex': True,
    'text.latex.preamble': r'\usepackage{times}\usepackage{amsmath,amssymb}',
    'axes.unicode_minus': False,
})

# 下面你的原代码完全不变
slist = np.arange(1,145)
svl_fullcm = np.load('sc_fullcm.npy')
svl_originalcm_n1 = np.load('sc_originalcm_n1.npy')
svl_originalcm_n3 = np.load('sc_originalcm_n2.npy')
svl_originalcm_n5 = np.load('sc_originalcm_n3.npy')
svl_rotatedcm_n1 = np.load('sc_rotatedcm_n1.npy')
svl_rotatedcm_n3 = np.load('sc_rotatedcm_n2.npy')
svl_rotatedcm_n5 = np.load('sc_rotatedcm_n3.npy')

plt.figure(figsize=(8.0, 4.8))
plt.title(r'$\boldsymbol{\mathrm{Free\ Fermion}}$')
plt.xlabel(r'$\boldsymbol{\mathrm{Indices}}$')
plt.ylabel(r'$\boldsymbol{\mathrm{Rescaled\ singular \ values}}$')
plt.plot(slist, svl_fullcm, label = r'$\boldsymbol{\mathrm{full\ CM}}$')
plt.plot(slist, svl_originalcm_n1,  '--', 
         label=r'$\boldsymbol{|\mathcal{S}| = 256, \mathrm{original}}$',   c='royalblue')
plt.plot(slist, svl_rotatedcm_n1, 
         label=r'$\boldsymbol{|\mathcal{S}| = 256, \mathrm{rotated}}$' , c='royalblue')
plt.plot(slist, svl_originalcm_n3, '--', 
         label=r'$\boldsymbol{|\mathcal{S}| = 512, \mathrm{original}}$', c='orange')
plt.plot(slist, svl_rotatedcm_n3,
         label=r'$\boldsymbol{|\mathcal{S}| = 512, \mathrm{rotated}}$', c='orange')
# plt.plot(slist, svl_originalcm_n5, '--', 
        #  label=r'$\boldsymbol{|\mathcal{S}| = 768, \mathrm{original}}$', c='red')
# plt.plot(slist, svl_rotatedcm_n5,
        #  label=r'$\boldsymbol{|\mathcal{S}| = 768, \mathrm{rotated}}$', c='red')
plt.yscale('log')
plt.legend()

ax = plt.gca()
ax.set_xticks(np.arange(0, 145, 30))
ax.set_xticklabels([rf'$\boldsymbol{{{int(x)}}}$' for x in np.arange(0, 145, 30)])

# Set y-axis limits FIRST
ax.set_ylim(1e-6, 1e-2)

# Now get (or define) y-ticks within this range
# Option A: Let Matplotlib choose (may include non-power-of-10)
# yticks = ax.get_yticks()
# yticks = yticks[(yticks >= 1e-4) & (yticks <= 1)]

# Option B (Recommended): Use explicit powers of 10 for clean log-scale labels
yticks = np.logspace(-8, -2, 7)  # [1e-4, 1e-3, 1e-2, 1e-1, 1e0]

ytick_labels = []
for y in yticks:
    exp = int(round(np.log10(y)))
    if exp == -2:
        label = r'$\boldsymbol{10^{-2}}$'
    elif exp == -3:
        label = r'$\boldsymbol{10^{-3}}$'
    elif exp == -4:
        label = r'$\boldsymbol{10^{-4}}$'
    elif exp == -5:
        label = r'$\boldsymbol{10^{-5}}$'
    elif exp == -6:
        label = r'$\boldsymbol{10^{-6}}$'
    elif exp == -7:
        label = r'$\boldsymbol{10^{-7}}$'
    elif exp == -8:
        label = r'$\boldsymbol{10^{-8}}$'
    ytick_labels.append(label)

ax.set_yticks(yticks)
ax.set_yticklabels(ytick_labels)

plt.tight_layout()
plt.savefig('FIG_stronglycorrelated.pdf', bbox_inches='tight', pad_inches=0.02, dpi=600)

plt.show()


slist = np.arange(1,257)
svl_fullcm = np.load('ff_fullcm.npy')
svl_originalcm_n1 = np.load('ff_originalcm_n1.npy')
svl_originalcm_n3 = np.load('ff_originalcm_n2.npy')
svl_originalcm_n5 = np.load('ff_originalcm_n3.npy')
svl_rotatedcm_n1 = np.load('ff_rotatedcm_n1.npy')
svl_rotatedcm_n3 = np.load('ff_rotatedcm_n2.npy')
svl_rotatedcm_n5 = np.load('ff_rotatedcm_n3.npy')

plt.figure(figsize=(8.0, 4.8))
plt.title(r'$\boldsymbol{\mathrm{Free\ Fermion}}$')
plt.xlabel(r'$\boldsymbol{\mathrm{Indices}}$')
plt.ylabel(r'$\boldsymbol{\mathrm{Rescaled\ singular \ values}}$')
plt.plot(slist, svl_fullcm, label = r'$\boldsymbol{\mathrm{full\ CM}}$')
plt.plot(slist, svl_originalcm_n1,  '--', 
         label=r'$\boldsymbol{|\mathcal{S}| = 256, \mathrm{original}}$',   c='royalblue')
plt.plot(slist, svl_rotatedcm_n1, 
         label=r'$\boldsymbol{|\mathcal{S}| = 256, \mathrm{rotated}}$' , c='royalblue')
plt.plot(slist, svl_originalcm_n3, '--', 
         label=r'$\boldsymbol{|\mathcal{S}| = 512, \mathrm{original}}$', c='orange')
plt.plot(slist, svl_rotatedcm_n3,
         label=r'$\boldsymbol{|\mathcal{S}| = 512, \mathrm{rotated}}$', c='orange')
# plt.plot(slist, svl_originalcm_n5, '--', 
        #  label=r'$\boldsymbol{|\mathcal{S}| = 768, \mathrm{original}}$', c='red')
# plt.plot(slist, svl_rotatedcm_n5,
        #  label=r'$\boldsymbol{|\mathcal{S}| = 768, \mathrm{rotated}}$', c='red')
plt.yscale('log')
plt.legend()

ax = plt.gca()
ax.set_xticks(np.arange(0, 257, 50))
ax.set_xticklabels([rf'$\boldsymbol{{{int(x)}}}$' for x in np.arange(0, 257, 50)])

# Set y-axis limits FIRST
ax.set_ylim(1e-6, 1e-2)

# Now get (or define) y-ticks within this range
# Option A: Let Matplotlib choose (may include non-power-of-10)
# yticks = ax.get_yticks()
# yticks = yticks[(yticks >= 1e-4) & (yticks <= 1)]

# Option B (Recommended): Use explicit powers of 10 for clean log-scale labels
yticks = np.logspace(-8, -2, 7)  # [1e-4, 1e-3, 1e-2, 1e-1, 1e0]

ytick_labels = []
for y in yticks:
    exp = int(round(np.log10(y)))
    if exp == -2:
        label = r'$\boldsymbol{10^{-2}}$'
    elif exp == -3:
        label = r'$\boldsymbol{10^{-3}}$'
    elif exp == -4:
        label = r'$\boldsymbol{10^{-4}}$'
    elif exp == -5:
        label = r'$\boldsymbol{10^{-5}}$'
    elif exp == -6:
        label = r'$\boldsymbol{10^{-6}}$'
    elif exp == -7:
        label = r'$\boldsymbol{10^{-7}}$'
    elif exp == -8:
        label = r'$\boldsymbol{10^{-8}}$'
    ytick_labels.append(label)

ax.set_yticks(yticks)
ax.set_yticklabels(ytick_labels)

plt.tight_layout()


plt.show()