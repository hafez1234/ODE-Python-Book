# حقل الاتجاه للمعادلة y' = x - y مع بعض منحنيات الحل
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def f(x, y):
    return x - y

def slope_field(f, xlim, ylim, n=21):
    # يرسم قطعاً قصيرة ميلها f(x, y) عند شبكة من النقاط
    X, Y = np.meshgrid(np.linspace(*xlim, n), np.linspace(*ylim, n))
    S = f(X, Y)
    ax, ay = xlim[1] - xlim[0], ylim[1] - ylim[0]   # مدى كل محور
    L = np.hypot(1 / ax, S / ay) * n / 0.7          # لتوحيد أطوال القطع
    plt.quiver(X, Y, 1 / L, S / L, angles="xy", scale_units="xy", scale=1,
               color="0.45", width=0.003, headwidth=0, headlength=0,
               headaxislength=0, pivot="mid")

slope_field(f, (-3, 3), (-3, 3))
for y0 in [-3, -2, -1, 0, 1, 2, 3]:
    sol = solve_ivp(f, [-3, 3], [y0], max_step=0.02)
    plt.plot(sol.t, sol.y[0], lw=1.8)
plt.plot([-3, 3], [-4, 2], "k--", lw=1.5, label="$y=x-1$")
plt.xlim(-3, 3); plt.ylim(-3, 3); plt.xlabel("$x$"); plt.ylabel("$y$")
plt.legend(loc="upper left")
plt.show()
