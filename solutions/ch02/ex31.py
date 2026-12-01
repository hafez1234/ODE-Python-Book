# التمرين 2.31: سرعة الإفلات من القمر، ومسار جسم أُطلق رأسياً بسرعة 2 km/s
# النموذج نفسه في البرنامج reducible.py مع قيم القمر: r'' = -g R^2 / r^2
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
g, R = 1.62, 1.737e6                      # m/s^2 ، m
v_esc = np.sqrt(2 * g * R)
print(f"escape velocity from the Moon = {v_esc / 1000:.2f} km/s")

def rhs(t, z):                            # z = [r, v]
    return [z[1], -g * R**2 / z[0]**2]

def back(t, z):                           # نوقف الحل عند العودة إلى السطح
    return z[0] - R
back.terminal = True
back.direction = -1

v0 = 2e3
s = solve_ivp(rhs, [0, 20 * 3600], [R, v0], events=back,
              max_step=60, rtol=1e-9, atol=1.0)
r_max = g * R**2 / (g * R - v0**2 / 2)    # من تكامل الطاقة
print(f"v0 = 2 km/s: max r/R = {s.y[0].max() / R:.3f} (formula {r_max / R:.3f})")
print(f"max altitude = {(r_max - R) / 1000:.0f} km, back after {s.t[-1] / 3600:.2f} h")

plt.plot(s.t / 3600, s.y[0] / R)
plt.xlabel("$t$ (hours)"); plt.ylabel("$r / R$")
plt.title("Moon: vertical launch at 2 km/s")
plt.savefig(os.path.join(HERE, "ex31.png"), dpi=120, bbox_inches="tight")
