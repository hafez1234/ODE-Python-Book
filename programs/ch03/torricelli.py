# قانون توريشيلي: تفريغ خزان أسطواني من ثقب في قاعه
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

g = 9.81
A_tank = np.pi * 0.5**2          # مساحة مقطع الخزان (نصف قطر 0.5 م)
a_hole = np.pi * 0.02**2         # مساحة الثقب (نصف قطر 2 سم)
h0 = 2.0                          # الارتفاع الابتدائي بالمتر
T_empty = (A_tank / a_hole) * np.sqrt(2 * h0 / g)
print(f"time to empty = {T_empty:.1f} s = {T_empty/60:.2f} min")

def rhs(t, h):
    return [-(a_hole / A_tank) * np.sqrt(2 * g * max(h[0], 0))]
sol = solve_ivp(rhs, [0, T_empty], [h0], max_step=1)
t = np.linspace(0, T_empty, 300)
h_exact = (np.sqrt(h0) - (a_hole / A_tank) * np.sqrt(g / 2) * t)**2
plt.plot(t, h_exact, label="exact")
plt.plot(sol.t[::40], sol.y[0][::40], "o", ms=4, label="solve_ivp")
plt.xlabel("$t$ (s)"); plt.ylabel("$h$ (m)"); plt.legend()
plt.show()
