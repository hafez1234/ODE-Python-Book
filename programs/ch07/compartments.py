# نموذج الحجرتين للدواء: x1 في الدم ، x2 في الأنسجة
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

k10, k12, k21, dose = 0.3, 0.4, 0.3, 100.0            # الثوابت لكل ساعة، والجرعة بالملغ
rhs = lambda t, z: [-(k10 + k12) * z[0] + k21 * z[1], k12 * z[0] - k21 * z[1]]
t = np.linspace(0, 30, 600)
s = solve_ivp(rhs, [0, 30], [dose, 0], t_eval=t, rtol=1e-10, atol=1e-10)

x1 = 25 * np.exp(-0.1 * t) + 75 * np.exp(-0.9 * t)   # الحل بطريقة الحذف
x2 = 50 * (np.exp(-0.1 * t) - np.exp(-0.9 * t))
print(f"max error x1 = {np.abs(s.y[0] - x1).max():.1e},  x2 = {np.abs(s.y[1] - x2).max():.1e}")
tm = np.log(9) / 0.8
print(f"tissue peak at t = {tm:.3f} h,  x2 = {50 * (np.exp(-0.1 * tm) - np.exp(-0.9 * tm)):.2f} mg")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.3))
a1.plot(t, x1, label="blood $x_1$"); a1.plot(t, x2, "--", label="tissue $x_2$")
a1.set_xlabel("$t$ (h)"); a1.set_ylabel("amount (mg)"); a1.legend()
a2.semilogy(t, x1); a2.semilogy(t, 25 * np.exp(-0.1 * t), ":", color="gray", label=r"$25e^{-0.1t}$")
a2.set_xlabel("$t$ (h)"); a2.set_ylabel("$x_1$ (log scale)"); a2.legend()
plt.tight_layout(); plt.show()
