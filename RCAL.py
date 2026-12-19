import matplotlib.pyplot as plt
import numpy as np

# ==========================
# 数据
# ==========================
rcal = [0.05, 0.06, 0.07, 0.08, 0.09, 0.10, 0.11]
mcc  = [0.5678, 0.5767, 0.5866, 0.6027, 0.5887, 0.5752, 0.5654]

# 最佳点
best_idx = np.argmax(mcc)
best_x = rcal[best_idx]
best_y = mcc[best_idx]

# ==========================
# 绘图
# ==========================
plt.figure(figsize=(7,5), dpi=300)

plt.plot(
    rcal,
    mcc,
    color="#1f77b4",
    linewidth=2.5,
    marker='o',
    markersize=8,
    markerfacecolor='white',
    markeredgecolor="#1f77b4",
    markeredgewidth=2
)

# 标出最佳点
plt.scatter(best_x, best_y,
            color='red',
            s=90,
            zorder=5)

# 给每个点添加数值
for x, y in zip(rcal, mcc):
    if x == best_x:
        plt.text(
            x,
            y + 0.0018,
            f"{y:.4f}",
            ha='center',
            fontsize=11,
            color='red',
            fontweight='bold'
        )
    else:
        plt.text(
            x,
            y + 0.0015,
            f"{y:.4f}",
            ha='center',
            fontsize=10,
            color='black'
        )

# 标注最佳参数
plt.annotate(
    "Best (λ=0.08)",
    xy=(best_x, best_y),
    xytext=(0.087, 0.606),
    fontsize=11,
    color="red",
    arrowprops=dict(
        arrowstyle="->",
        color="red",
        lw=1.5
    )
)

# 坐标轴
plt.xlabel("RCAL coefficient λ", fontsize=13, family="Times New Roman")
plt.ylabel("MCC", fontsize=13, family="Times New Roman")

plt.xticks(rcal, fontsize=11, family="Times New Roman")
plt.yticks(fontsize=11, family="Times New Roman")

# 设置坐标范围
plt.xlim(0.045, 0.115)
plt.ylim(0.56, 0.61)

# 去掉网格，更接近Origin
plt.grid(False)

# 坐标轴刻度向内
plt.tick_params(direction='in', length=5, width=1.2)

# 边框加粗
ax = plt.gca()
for spine in ax.spines.values():
    spine.set_linewidth(1.2)

plt.tight_layout()

plt.savefig("RCAL_MCC.png", dpi=600, bbox_inches="tight")
plt.savefig("RCAL_MCC.pdf", bbox_inches="tight")

plt.show()