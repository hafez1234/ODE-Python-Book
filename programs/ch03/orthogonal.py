# المسارات المتعامدة: القطوع المكافئة y = C x^2 والقطوع الناقصة x^2/2 + y^2 = k
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2, 2, 400)
for C in [-2, -1, -0.5, -0.2, 0.2, 0.5, 1, 2]:
    plt.plot(x, C * x**2, color="C0", lw=1.3)
th = np.linspace(0, 2 * np.pi, 400)
for kk in [0.1, 0.3, 0.6, 1.0, 1.5, 2.0]:
    plt.plot(np.sqrt(2 * kk) * np.cos(th), np.sqrt(kk) * np.sin(th), color="C1", lw=1.6)
plt.plot([], [], color="C0", label="$y=Cx^2$")
plt.plot([], [], color="C1", label="$x^2/2+y^2=k$")
plt.xlim(-2, 2); plt.ylim(-1.6, 1.6); plt.gca().set_aspect("equal")
plt.xlabel("$x$"); plt.ylabel("$y$"); plt.legend(loc="upper right", fontsize=9)
plt.show()
