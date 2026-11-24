# ثلاثة مقاييس للوباء بدلالة R0 : الحجم النهائي ، القمة ، عتبة مناعة القطيع
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

R0 = np.linspace(1.001, 6, 500)
final = [brentq(lambda r: 1 - r - np.exp(-R * r), 1e-9, 1) for R in R0]   # 1 - r = exp(-R0 r)
peak = 1 - (1 + np.log(R0)) / R0
herd = 1 - 1 / R0
for R in [1.5, 2.5, 4]:
    r = brentq(lambda r: 1 - r - np.exp(-R * r), 1e-9, 1)
    print(f"R0 = {R}: final size {r:.3f}, peak {1 - (1 + np.log(R)) / R:.3f}, herd threshold {1 - 1 / R:.3f}")
fig, ax = plt.subplots(figsize=(6.2, 3.5))
ax.plot(R0, final, label=r"final size $r_\infty$")
ax.plot(R0, herd, label=r"herd immunity $1-1/R_0$")
ax.plot(R0, peak, label=r"peak $I_{\max}/N$")
ax.fill_between(R0, herd, final, color="C0", alpha=0.08)
ax.set_xlabel("$R_0$"); ax.set_ylabel("fraction of population"); ax.set_xlim(1, 6); ax.set_ylim(0, 1.02)
ax.legend(fontsize=9, loc="lower right"); plt.tight_layout(); plt.show()
