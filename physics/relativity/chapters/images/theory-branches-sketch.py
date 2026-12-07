# -*- coding: utf-8 -*-
"""序言主线图：恒速群框架下的理论分支（与 theory-branches-sketch.png 同名配套）。"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon, Circle
from matplotlib.path import Path

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['mathtext.fontset'] = 'dejavusans'

# 画布按 A4 版心缩放后仍可读：10 英寸宽、300 dpi、字号 15pt
fig, ax = plt.subplots(figsize=(10, 10), dpi=300)
fig.patch.set_facecolor('white')
ax.set_facecolor('white')
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')
fig.subplots_adjust(left=0, right=1, top=1, bottom=0)

C_ROOT = '#4a5c69'
C_TRUNK = '#3e505d'
C_BOX = '#f1f4f7'
C_BOX_B = '#aebbc5'
C_LIM = '#f6efdd'
C_LIM_B = '#b39454'
C_LEAF = '#356349'
C_TXT = '#33414c'
C_LIM_TXT = '#6f5728'
C_LINE = '#899aa7'


def box(x, y, w, h, text, fc, ec, tc, fs=15, lw=1.8, z=4):
    r = min(1.1, h * 0.15)
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle=f"round,pad=0,rounding_size={r}",
                                facecolor=fc, edgecolor=ec, linewidth=lw, zorder=z))
    ax.text(x, y, text, ha='center', va='center', fontsize=fs,
            color=tc, linespacing=1.2, zorder=z + 1)


def arrow(x1, y1, x2, y2, lw=2.2, ms=15, color=C_LINE, z=2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 arrowstyle='-|>', mutation_scale=ms,
                                 linewidth=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=z))


def curve(p0, p1, p2, p3, lw=2.2, ms=15, color=C_LINE):
    path = Path([p0, p1, p2, p3],
                [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4])
    ax.add_patch(FancyArrowPatch(path=path, arrowstyle='-|>', mutation_scale=ms,
                                 linewidth=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=2))


def plus_badge(x, y, r=1.15):
    ax.add_patch(Circle((x, y), r, facecolor='white', edgecolor='#b39454',
                        linewidth=1.8, zorder=6))
    ax.text(x, y, '+', ha='center', va='center', fontsize=12,
            fontweight='bold', color='#9a762c', zorder=7)


# 标题（说明文字留给正文）
ax.text(50, 97.5, '恒速群框架', ha='center', va='center',
        fontsize=21, fontweight='bold', color='#23313c')

# 根须
for x0, x1 in [(47, 43), (50, 50), (53, 57)]:
    ax.plot([x0, x1], [2.5, 0.8], color='#aebbc5', lw=1.8,
            solid_capstyle='round', zorder=1)

# 纵向依赖：保斜率群 → 恒速群 → G_K
arrow(50, 9.5, 50, 13.5, lw=6, ms=19, color=C_ROOT)
arrow(50, 20.5, 50, 23, lw=5, ms=19, color=C_TRUNK)

# 树干：单参数群族 G_K
trunk = Polygon([(40, 23), (60, 23), (55, 36), (45, 36)],
                closed=True, facecolor=C_TRUNK, edgecolor='none', zorder=2)
ax.add_patch(trunk)
ax.text(50, 29.5, '单参数群族 $G_K$', ha='center', va='center',
        fontsize=15, color='white', zorder=4)

# 公理组侧输入 G_K（避开树干文字）
arrow(72, 25.5, 59.5, 25.5, lw=2.2, ms=15, color=C_LINE)

# 从 G_K 分出的四个方向
curve((45, 36), (38, 40), (16, 36), (9, 39))
curve((48, 36), (44, 39), (32, 37), (29, 39))
arrow(52, 36, 52, 39)
curve((54, 36), (68, 37), (82, 36), (86, 39))

# 条件层 → 结果层
for x1 in (9, 29, 52, 86):
    arrow(x1, 45, x1, 48.25, lw=1.8, ms=12)

# 恒速群丛 → 三条派生支
curve((46, 55.75), (36, 59), (20, 56), (16, 59.5))
arrow(50, 55.75, 48, 59.5, lw=1.8, ms=12)
curve((56, 55.75), (66, 58), (74, 56), (78, 59.5))

# 各支竖直箭头
for x1, y1, y2 in [
    (16, 66.5, 68.5),
    (48, 66.5, 68.5), (48, 75.5, 77.5), (48, 84.5, 86.25),
    (78, 66.5, 68.5), (78, 75.5, 77.5), (78, 84.5, 86.25),
]:
    arrow(x1, y1, x1, y2, lw=1.8, ms=12)

# —— 节点 ——
# 根与干
box(50, 6, 26, 7, '保斜率群', C_ROOT, C_ROOT, 'white', fs=15)
box(50, 17, 26, 7, '恒速群', C_ROOT, C_ROOT, 'white', fs=15)
box(84, 25.5, 24, 7, '公理组 (A1)–(A4)', C_BOX, C_BOX_B, C_TXT, fs=14)

# 取值 / 极限方向（第 2 章，借用的分类结果）
box(9, 42, 16, 6, '$K=c$', C_LIM, C_LIM_B, C_LIM_TXT, fs=15)
box(29, 42, 16, 6, '$K\\to\\infty$', C_LIM, C_LIM_B, C_LIM_TXT, fs=15)
box(86, 42, 16, 6, '$K\\to0$', C_LIM, C_LIM_B, C_LIM_TXT, fs=15)
box(9, 52, 17, 7.5, '洛伦兹变换', C_LEAF, C_LEAF, 'white', fs=14)
box(29, 52, 17, 7.5, '伽利略结构', C_BOX, C_BOX_B, C_TXT, fs=14)
box(86, 52, 17, 7.5, '卡罗尔极限', C_BOX, C_BOX_B, C_TXT, fs=14)

# 升级为场（本书新增）→ 共同底座
box(52, 42, 22, 6, '逐点化 $K(p)$', C_LIM, C_LIM_B, C_LIM_TXT, fs=14.5)
box(52, 52, 24, 7.5, '恒速群丛 $G_{K(p)}$', C_TRUNK, C_TRUNK, 'white', fs=14.5)

# 左支：波动方程（对角约定）
box(16, 63, 22, 7, '变系数波动方程', C_BOX, C_BOX_B, C_TXT, fs=14)
box(16, 72, 22, 7, '非相对论极限不存在', C_LEAF, C_LEAF, 'white', fs=13.2)

# 中支：引力路线
box(48, 63, 24, 7, '标架约定下的曲率', C_BOX, C_BOX_B, C_TXT, fs=14)
box(48, 72, 24, 7, '标架完备化', C_BOX, C_BOX_B, C_TXT, fs=14)
box(48, 81, 24, 7, '真空场方程', C_BOX, C_BOX_B, C_TXT, fs=14)
box(48, 90, 24, 7.5, '真空球对称解', C_LEAF, C_LEAF, 'white', fs=14.5)

# 右支：量子路线
box(78, 63, 24, 7, '相态取定', C_BOX, C_BOX_B, C_TXT, fs=14)
box(78, 72, 24, 7, '射线表示与幺正性', C_BOX, C_BOX_B, C_TXT, fs=13.6)
box(78, 81, 24, 7, '唯一中央扩张', C_BOX, C_BOX_B, C_TXT, fs=14)
box(78, 90, 24, 7.5, '非相对论量子力学', C_LEAF, C_LEAF, 'white', fs=13.8)

# “+”：在底座之外另行引入的前提、公理或处置改变
for bx, by in [
    (73.6, 27.6),   # 公理组
    (42.6, 43.7),   # 逐点化 K(p)
    (37.6, 74.1),   # 标架完备化
    (37.6, 83.1),   # 真空场方程
    (67.6, 65.1),   # 相态取定
    (67.6, 74.1),   # 射线表示与幺正性
]:
    plus_badge(bx, by)

from pathlib import Path

# 输出到本脚本所在目录，与图片同名配套
out = Path(__file__).with_name('theory-branches-sketch.png')
fig.savefig(out, dpi=300, facecolor='white')
plt.close(fig)
print(out)
