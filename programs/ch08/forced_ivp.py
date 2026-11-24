# x'' + 2x' + 5x = 10 cos t من السكون: الحل العابر والحل المستقر
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

t = np.linspace(0, 15, 1000)
s = solve_ivp(lambda t, u: [u[1], 10 * np.cos(t) - 2 * u[1] - 5 * u[0]], [0, 15], [0, 0],
              t_eval=t, rtol=1e-10, atol=1e-12)
x_ss = 2 * np.cos(t) + np.sin(t)
x_tr = -np.exp(-t) * (2 * np.cos(2 * t) + 1.5 * np.sin(2 * t))
print(f"max |numeric - exact| = {np.abs(s.y[0] - (x_ss + x_tr)).max():.1e}")
print(f"steady amplitude = {np.sqrt(5):.4f},  phase lag = {np.arctan2(1, 2):.4f} rad")
plt.plot(t, s.y[0], label="$x(t)$")
plt.plot(t, x_ss, "--", label="steady state")
plt.plot(t, x_tr, ":", label="transient")
plt.xlabel("$t$"); plt.legend()
plt.show()
