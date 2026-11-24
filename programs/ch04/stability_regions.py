# مناطق الاستقرار لأويلر وهيون و RK4
# لكل طريقة: y_{n+1} = R(z) y_n حيث z = h*lambda
# والحل العددي يتلاشى إذا كان |R(z)| < 1
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

R = {"Euler": lambda z: 1 + z,
     "Heun":  lambda z: 1 + z + z**2 / 2,
     "RK4":   lambda z: 1 + z + z**2 / 2 + z**3 / 6 + z**4 / 24}
for name, Rz in R.items():                  # الحد على المحور الحقيقي السالب
    a = brentq(lambda x: abs(Rz(x)) - 1, -3.5, -1.5)
    print(f"{name:5s}: y' = -lam*y decays numerically iff 0 < h*lam < {-a:.3f}")

x, y = np.meshgrid(np.linspace(-3.5, 1, 500), np.linspace(-3.2, 3.2, 500))
z = x + 1j * y
fig, ax = plt.subplots(figsize=(5.2, 4.2))
for (name, Rz), col in zip(R.items(), ["C3", "C1", "C0"]):
    ax.contour(x, y, abs(Rz(z)), levels=[1], colors=col, linewidths=2)
    ax.plot([], [], color=col, lw=2, label=name)
ax.axhline(0, color="k", lw=0.6); ax.axvline(0, color="k", lw=0.6)
ax.set_aspect("equal")
ax.set_xlabel(r"Re$(z)$,  $z=h\lambda$"); ax.set_ylabel(r"Im$(z)$")
ax.legend(loc="upper left")
plt.show()
