# الرنين والضربات: y'' + 4y = cos(w x) ، y(0) = y'(0) = 0
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

x = np.linspace(0, 40, 2000)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.2), sharey=True)
for ax, w in [(a1, 1.8), (a2, 2.0)]:
    s = solve_ivp(lambda t, z: [z[1], np.cos(w * t) - 4 * z[0]], [0, 40], [0, 0],
                  t_eval=x, rtol=1e-10, atol=1e-12)
    if w == 2.0:
        exact = x * np.sin(2 * x) / 4                           # رنين
        ax.plot(x, x / 4, "--", color="gray", lw=1); ax.plot(x, -x / 4, "--", color="gray", lw=1)
    else:
        exact = (np.cos(w * x) - np.cos(2 * x)) / (4 - w**2)   # ضربات
    print(f"w = {w}:  max |numeric - exact| = {np.abs(s.y[0] - exact).max():.1e}")
    ax.plot(x, s.y[0], lw=1.3)
    ax.set_title(rf"$\omega = {w}$"); ax.set_xlabel("$x$")
a1.set_ylabel("$y$")
plt.tight_layout(); plt.show()
