# طريقة الإطلاق:  y'' = y + x ,  y(0) = 0 ,  y(1) = 0   (الحل الدقيق  sinh x / sinh 1 - x)
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

rhs = lambda x, u: [u[1], u[0] + x]
def shoot(s):                                   # نطلق بميل s ونرجع y(1)
    return solve_ivp(rhs, [0, 1], [0, s], rtol=1e-11, atol=1e-12).y[0, -1]
F0, F1 = shoot(0.0), shoot(-0.5)                # طلقتان تجريبيتان
print(f"s = 0:     y(1) = {F0:.6f}\ns = -0.5:  y(1) = {F1:.6f}")
s_star = -0.5 * F0 / (F0 - F1)                      # y(1; s) خطية في s : القاطع دقيق
exact = 1 / np.sinh(1) - 1                      # y'(0) الدقيق
print(f"s* = {s_star:.10f}   exact y'(0) = {exact:.10f}")

x = np.linspace(0, 1, 200)
fig, ax = plt.subplots(figsize=(6.2, 3.4))
for s, st in [(0.0, "--"), (-0.5, "--"), (s_star, "-")]:
    y = solve_ivp(rhs, [0, 1], [0, s], t_eval=x, rtol=1e-11).y[0]
    ax.plot(x, y, st, lw=1.8 if st == "-" else 1.2, label=f"$s={s:.4f}$")
ax.plot(1, 0, "ko", ms=6); ax.axhline(0, color="k", lw=0.6)
ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.legend(fontsize=9, loc="upper left"); ax.set_ylim(-0.45, 0.25)
plt.tight_layout(); plt.show()
