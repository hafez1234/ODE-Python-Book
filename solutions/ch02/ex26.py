# التمرين 2.26: عائلة حلول y' = y^2 - 4 مع حقل الاتجاه
# الحلول التي تبدأ فوق y = 2 تنفجر في زمن منتهٍ (باللون الأحمر)، والبقية تقترب من y = -2
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
f = lambda x, y: y**2 - 4

X, Y = np.meshgrid(np.linspace(0, 2, 21), np.linspace(-4, 4, 21))
S = f(X, Y)
L = np.hypot(1 / 2, S / 8) * 21 / 0.7
plt.quiver(X, Y, 1 / L, S / L, angles="xy", scale_units="xy", scale=1,
           color="0.6", width=0.003, headwidth=0, headlength=0,
           headaxislength=0, pivot="mid")

def big(x, y):                  # نوقف الحل عندما يتجاوز |y| القيمة 50
    return abs(y[0]) - 50
big.terminal = True

for y0 in [-4, -3, -1, 0, 1, 1.9, 2.1, 2.5, 3, 4]:
    sol = solve_ivp(f, [0, 2], [y0], events=big, max_step=0.01)
    blew_up = sol.status == 1   # 1 تعني أن الحدث أوقف الحل
    plt.plot(sol.t, sol.y[0], color="C3" if blew_up else "C0", lw=1.6)
    if blew_up:
        print(f"y(0) = {y0:4}: blows up near x = {sol.t[-1]:.3f}")
plt.axhline(2, color="k", ls=":"); plt.axhline(-2, color="k", ls="--")
plt.xlim(0, 2); plt.ylim(-4, 4); plt.xlabel("$x$"); plt.ylabel("$y$")
plt.savefig(os.path.join(HERE, "ex26.png"), dpi=120)
