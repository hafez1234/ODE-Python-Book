# التمرين 1.16: حقل الاتجاه مع منحنيات حل لثلاث معادلات باستخدام الدالة slope_field
# (أ) y' = sin x - y : كل الحلول تقترب من حل دوري واحد (حد مستقر)
# (ب) y' = y(1 - y) : الحلول الموجبة تقترب من y = 1 ، و y = 0 غير مستقر
# (ج) y' = x^2 - y^2 : لقيم x الكبيرة تقترب حلول كثيرة من y = x ، وبعضها ينفجر نحو السالب
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))

def slope_field(f, xlim, ylim, n=21):
    # الدالة نفسها من البرنامج code/ch01/slope_field.py
    X, Y = np.meshgrid(np.linspace(*xlim, n), np.linspace(*ylim, n))
    S = f(X, Y)
    ax, ay = xlim[1] - xlim[0], ylim[1] - ylim[0]
    L = np.hypot(1 / ax, S / ay) * n / 0.7
    plt.quiver(X, Y, 1 / L, S / L, angles="xy", scale_units="xy", scale=1,
               color="0.45", width=0.003, headwidth=0, headlength=0,
               headaxislength=0, pivot="mid")

cases = [("a", lambda x, y: np.sin(x) - y, (0, 10), (-2, 2)),
         ("b", lambda x, y: y * (1 - y), (0, 6), (-1, 2)),
         ("c", lambda x, y: x**2 - y**2, (-3, 3), (-3, 3))]
for name, f, xl, yl in cases:
    plt.figure()
    slope_field(f, xl, yl)
    for y0 in np.linspace(*yl, 9):
        sol = solve_ivp(f, xl, [y0], max_step=0.02)
        plt.plot(sol.t, sol.y[0], lw=1.5)
    plt.xlim(*xl); plt.ylim(*yl)
    plt.xlabel("$x$"); plt.ylabel("$y$"); plt.title(f"case ({name})")
    plt.savefig(os.path.join(HERE, f"ex16{name}.png"), dpi=110)
    plt.close()
print("saved ex16a.png, ex16b.png, ex16c.png")
