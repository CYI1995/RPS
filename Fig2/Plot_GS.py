import numpy  as np
import scipy
import math
from scipy import linalg

import matplotlib.pyplot as plt


plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 14
plt.rcParams['axes.unicode_minus'] = False

# 关键三行（必须同时设置！）
plt.rcParams['text.usetex'] = True                          # 开启真 LaTeX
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

k1 = 48
X1 = np.arange(k1)
S1 = np.load('FullT_GS.npy')
S2 = np.load('OriginalT_GS.npy')
S3 = np.load('RandomT_GS.npy')



# ============================== 上下两张子图 ==============================
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.0, 9.8),
                               gridspec_kw={'hspace': 0.2})   # 两图间距超小

colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
markers = ['o', 's', 'd', '^', 'v']

ax1.plot(X1, S1[:k1], marker=markers[0], color=colors[0],
             lw=1.8, ms=7, label=r'$\boldsymbol{k}$')
ax1.plot(X1, S2[:k1], marker=markers[0], color=colors[0],
             lw=1.8, ms=7, label=r'$\boldsymbol{k}$')
ax1.plot(X1, S3[:k1], marker=markers[0], color=colors[0],
             lw=1.8, ms=7, label=r'$\boldsymbol{k}$')
ax1.set_xticks(np.linspace(1,48,8))
ax1.set_xticklabels([rf'$\boldsymbol{{{int(x)}}}$' for x in np.linspace(1,48,8)])
ax1.set_ylabel(r'$\boldsymbol{\mathrm{Ratio}}$')

ax1.legend(loc='lower right')

ax2.plot(X1, S1[:k1], marker=markers[0], color=colors[0],
             lw=1.8, ms=7, label=r'$\boldsymbol{k}$')
ax2.plot(X1, S2[:k1], marker=markers[0], color=colors[0],
             lw=1.8, ms=7, label=r'$\boldsymbol{k}$')
ax2.plot(X1, S3[:k1], marker=markers[0], color=colors[0],
             lw=1.8, ms=7, label=r'$\boldsymbol{k}$')
ax2.set_xticks(np.linspace(1,48,8))
ax2.set_xticklabels([rf'$\boldsymbol{{{int(x)}}}$' for x in np.linspace(1,48,8)])
ax2.set_ylabel(r'$\boldsymbol{\mathrm{Ratio}}$')


for ax in (ax1, ax2):
    ax.set_yticks(np.arange(0, 10.01, 2))
    ax.set_yticklabels([rf'$\boldsymbol{{{y:.1f}}}$' 
                        for y in np.arange(0, 10.01, 2)])
    ax.set_yscale('log')  # 设置 y 轴为对数
    ax.set_ylim(-0.02, 10.02)   # 可选：让两图 y 范围完全一致

plt.savefig('FIG.pdf', bbox_inches='tight', pad_inches=0.02, dpi=600)
plt.show()