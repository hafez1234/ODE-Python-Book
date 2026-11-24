# شرط روبن:  y(0) = 0 ,  y'(1) + y(1) = 0   =>   tan k = -k ,  lambda = k^2
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

g = lambda k: np.tan(k) + k
# في كل فترة ((j - 1/2) pi , j pi) جذر واحد بالضبط
ks = [brentq(g, (j - 0.5) * np.pi + 1e-9, j * np.pi) for j in range(1, 5)]
for j, k in enumerate(ks, 1):
    print(f"k_{j} = {k:.6f}   lambda_{j} = {k**2:.4f}   (j - 1/2) pi = {(j - 0.5) * np.pi:.4f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.4))
z = np.linspace(0.01, 12, 3000)
t = np.tan(z); t[np.abs(t) > 15] = np.nan                  # نخفي القفزات عند الخطوط المقاربة
a1.plot(z, t, lw=1.4, label=r"$\tan k$"); a1.plot(z, -z, lw=1.4, label=r"$-k$")
a1.plot(ks, -np.array(ks), "o", color="C3", ms=6)
a1.set_ylim(-13, 8); a1.set_xlabel("$k$"); a1.legend(fontsize=9, loc="lower left")
x = np.linspace(0, 1, 300)
for j, k in enumerate(ks[:3], 1):
    a2.plot(x, np.sin(k * x), lw=1.6, label=rf"$\sin({k:.3f}\,x)$")
a2.axhline(0, color="k", lw=0.6); a2.set_xlabel("$x$"); a2.set_ylim(-1.55, 1.15)
a2.legend(fontsize=8.5, loc="lower center", ncol=3, handlelength=1.2, columnspacing=0.8)
plt.tight_layout(); plt.show()
