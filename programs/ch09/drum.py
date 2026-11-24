# أنماط اهتزاز طبلة دائرية متناظرة حول المركز: u = J0(j_k r / a)
import numpy as np
import matplotlib.pyplot as plt
from scipy import special as S

j = S.jn_zeros(0, 4)
print("frequency ratios w_k / w_1 :", np.round(j / j[0], 4))
jm1 = np.array([S.jn_zeros(m, 1)[0] for m in (1, 2, 3)])   # الأنماط (1,1) و (2,1) و (3,1)
print("ideal ratios of modes (1,1), (2,1), (3,1):", np.round(jm1 / jm1[0], 4))
fig = plt.figure(figsize=(9, 3.2))
ax = fig.add_subplot(1, 4, 1)
r = np.linspace(0, 1, 300)
for k in range(3):
    ax.plot(r, S.j0(j[k] * r), label=f"$k={k+1}$")
ax.axhline(0, color="k", lw=0.6); ax.set_xlabel("$r/a$"); ax.legend(fontsize=8)
R, T = np.meshgrid(np.linspace(0, 1, 120), np.linspace(0, 2 * np.pi, 120))
for k in range(3):                                       # صورة النمط على سطح الطبلة
    a = fig.add_subplot(1, 4, k + 2, projection="polar")
    a.pcolormesh(T, R, S.j0(j[k] * R), cmap="RdBu_r", vmin=-1, vmax=1, shading="auto")
    a.set_xticks([]); a.set_yticks([]); a.set_title(f"mode {k+1}", fontsize=10)
plt.tight_layout(); plt.show()
