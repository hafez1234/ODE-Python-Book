# مستوى الأثر والمحدد: تصنيف نقطة الاتزان من tr(A) و det(A)
import numpy as np
import matplotlib.pyplot as plt

T = np.linspace(-4, 4, 400)
fig, ax = plt.subplots(figsize=(6.2, 4))
ax.plot(T, T**2 / 4, "k", lw=1.5)                      # det = tr^2 / 4
ax.axhline(0, color="k", lw=1.5); ax.axvline(0, color="k", lw=1.0, ymin=0.5)
ax.fill_between(T, -3, 0, color="C3", alpha=0.08)
ax.fill_between(T[T < 0], T[T < 0]**2 / 4, 5, color="C0", alpha=0.08)
ax.fill_between(T[T > 0], T[T > 0]**2 / 4, 5, color="C1", alpha=0.08)
txt = [(0, -1.5, "saddle"), (-2.9, 1.2, "stable\nnode"), (2.9, 1.2, "unstable\nnode"),
       (-1.4, 3.6, "stable\nspiral"), (1.4, 3.6, "unstable\nspiral"), (0.35, 4.4, "center")]
for x, y, s in txt:
    ax.text(x, y, s, ha="center", va="center", fontsize=9)
ax.annotate("", xy=(0, 4.1), xytext=(0.3, 4.3), arrowprops=dict(arrowstyle="->", lw=0.8))
ax.set_xlim(-4, 4); ax.set_ylim(-3, 5)
ax.set_xlabel(r"$\tau=\mathrm{tr}\,A$"); ax.set_ylabel(r"$\Delta=\det A$")
ax.text(2.6, 2.1, r"$\Delta=\tau^2/4$", fontsize=9)
plt.show()
