# التمرين 9.25: متسلسلة حل معادلة لجندر مع nu = 0.5 ومجاميعها الجزئية على [-1, 1]
# a_{k+2} = -(nu - k)(nu + k + 1) a_k / ((k+2)(k+1)) ، الحل الزوجي a0 = 1
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

nu, N = 0.5, 400
a = np.zeros(N + 1); a[0] = 1.0
for k in range(N - 1):
    a[k + 2] = -(nu - k) * (nu + k + 1) / ((k + 2) * (k + 1)) * a[k]
X = np.linspace(-1, 1, 801)
for n in [10, 40, 100, 400]:
    S = np.polyval(a[:n + 1][::-1], X)
    plt.plot(X, S, lw=1, label=f"degree {n}")
    print(f"degree {n:3d}: S(0.9) = {np.polyval(a[:n+1][::-1], 0.9):.6f},  S(1) = {S[-1]:.4f}")
# المعاملات لا تنتهي، وتتصرف مثل 1/k فتتباعد المتسلسلة ببطء (لوغاريتمياً) عند x = +-1
print("k * a_k for large even k:", [round(float(k * a[k]), 4) for k in (100, 200, 400)])
plt.xlabel("$x$"); plt.legend(); plt.ylim(-1, 4)
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ex25_legendre.png"))
