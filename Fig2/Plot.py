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
slist = np.arange(1,17)
svl_fullcm = np.load('svl_fullcm.npy')
svl_originalcm_n1 = np.load('svl_originalcm_n1.npy')
svl_originalcm_n3 = np.load('svl_originalcm_n3.npy')
svl_originalcm_n5 = np.load('svl_originalcm_n5.npy')
svl_rotatedcm_n1 = np.load('svl_rotatedcm_n1.npy')
svl_rotatedcm_n3 = np.load('svl_rotatedcm_n3.npy')
svl_rotatedcm_n5 = np.load('svl_rotatedcm_n5.npy')

plt.figure(figsize=(8.0, 4.8))
plt.xlabel(r'$\boldsymbol{\mathrm{Indices}}$')
plt.ylabel(r'$\boldsymbol{\mathrm{Rescaled\ singular \ values}}$')
plt.plot(slist, svl_fullcm, marker = 'd', label = r'$\boldsymbol{\mathrm{full\ CM}}$')
plt.plot(slist, svl_originalcm_n1,  '--', 
         label=r'$\boldsymbol{K = 32, \mathrm{original}}$',   c='royalblue',      marker='o')
plt.plot(slist, svl_rotatedcm_n1,    
         label=r'$\boldsymbol{K = 32, \mathrm{rotated}}$',       c='royalblue',      marker='o')
plt.plot(slist, svl_originalcm_n3, '--',
          label=r'$\boldsymbol{K = 64, \mathrm{original}}$', c='orange', marker='s')
plt.plot(slist, svl_rotatedcm_n3,   
           label=r'$\boldsymbol{K = 64, \mathrm{rotated}}$',     c='orange', marker='s')
#plt.plot(slist, svl_originalcm_n5, '--', 
#         label=r'$\boldsymbol{|\mathcal{S}| = 96, \mathrm{original}}$', c='red',      marker='^')
#plt.plot(slist, svl_rotatedcm_n5,    
#         label=r'$\boldsymbol{|\mathcal{S}| = 96, \mathrm{rotated}}$',      c='red',      marker='^')
plt.yscale('log')
plt.legend()

ax = plt.gca()
ax.set_xticks(np.arange(1, 17.1, 2))
ax.set_xticklabels([rf'$\boldsymbol{{{int(x)}}}$' for x in np.arange(1, 17.1, 2)])

# >>> Add this block for bold yticks <<<
yticks = ax.get_yticks()
# Filter out non-positive ticks (log scale may include 0 or negative in some edge cases)
yticks = yticks[yticks > 0]
# Format each as \boldsymbol{10^{exp}} or just \boldsymbol{val} if not power-of-10
ytick_labels = []
for y in yticks:
    # Try to represent as power of 10 if close enough
    logy = np.log10(y)
    if np.isclose(logy, round(logy), atol=1e-2):
        exp = int(round(logy))
        if exp == 0:
            label = r'$\boldsymbol{1}$'
        elif exp == 1:
            label = r'$\boldsymbol{10}$'
        else:
            label = rf'$\boldsymbol{{10^{{{exp}}}}}$'
    else:
        # Fallback: format with reasonable precision
        label = rf'$\boldsymbol{{{y:.2g}}}$'
    ytick_labels.append(label)

ax.set_yticklabels(ytick_labels)

plt.tight_layout()
plt.savefig('FIG_trialstate.pdf', bbox_inches='tight', pad_inches=0.02, dpi=600)

plt.show()