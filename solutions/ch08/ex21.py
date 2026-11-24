# التمرين 8.21: تحريك بندول غير خطي بدلاً من النابض
# نحل theta'' + (g/L) sin(theta) = 0 بـ solve_ivp من زاوية 170 درجة
# ونحفظ صورة متحركة GIF في المجلد نفسه
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from scipy.integrate import solve_ivp

g, L = 9.81, 1.0
th0 = np.radians(170)
T = np.linspace(0, 8, 240)
sol = solve_ivp(lambda t, u: [u[1], -g / L * np.sin(u[0])], [0, 8], [th0, 0],
                t_eval=T, rtol=1e-10, atol=1e-12)
th, w = sol.y

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.5, 3.4), gridspec_kw={"width_ratios": [1, 1.6]})
a1.set_xlim(-1.2, 1.2); a1.set_ylim(-1.2, 1.2); a1.set_aspect("equal"); a1.axis("off")
rod, = a1.plot([], [], "k-", lw=1.5)
bob, = a1.plot([], [], "o", color="C1", ms=12)
# صورة الطور: المسار كاملاً ونقطة متحركة
a2.plot(th, w, color="0.8")
dot, = a2.plot([], [], "o", color="C1")
a2.set_xlabel(r"$\theta$"); a2.set_ylabel(r"$\theta'$")

def update(k):
    x, y = L * np.sin(th[k]), -L * np.cos(th[k])
    rod.set_data([0, x], [0, y]); bob.set_data([x], [y])
    dot.set_data([th[k]], [w[k]])
    return rod, bob, dot

here = os.path.dirname(os.path.abspath(__file__))
anim = FuncAnimation(fig, update, frames=len(T), interval=33)
anim.save(os.path.join(here, "ex21_pendulum.gif"), writer=PillowWriter(fps=30))
update(len(T) // 5)
plt.tight_layout(); plt.savefig(os.path.join(here, "ex21_pendulum.png"))
# البندول يتلكأ قرب القمة: السرعة الزاوية صغيرة جداً قرب theta = 170 درجة
print(f"time spent with |theta| > 150 deg: {np.mean(np.abs(th) > np.radians(150)):.0%} of the run")
