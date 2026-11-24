# التمرين 8.22: منحنى الاستجابة الترددية عددياً ومقارنته بالصيغة
# x'' + 2 zeta x' + x = cos(r t)  (omega0 = 1 ، F0/k = 1)
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

zeta = 0.1
r_vals = np.linspace(0.2, 2.5, 47)
M_num = []
for r in r_vals:
    t_end = 60 / zeta                 # زمن كاف لاضمحلال الحل العابر
    s = solve_ivp(lambda t, u: [u[1], np.cos(r * t) - 2 * zeta * u[1] - u[0]],
                  [0, t_end], [0, 0], rtol=1e-9, atol=1e-11, dense_output=True)
    tt = np.linspace(t_end - 4 * 2 * np.pi / r, t_end, 2000)   # آخر أربع دورات
    M_num.append(np.abs(s.sol(tt)[0]).max())
M_num = np.array(M_num)
M_exact = 1 / np.sqrt((1 - r_vals**2)**2 + (2 * zeta * r_vals)**2)
print(f"max relative difference = {np.max(np.abs(M_num - M_exact) / M_exact):.1e}")
plt.plot(r_vals, M_exact, label="formula")
plt.plot(r_vals, M_num, "o", ms=3, label="solve_ivp")
plt.xlabel(r"$\omega/\omega_0$"); plt.ylabel("$M$"); plt.legend()
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ex22_response.png"))
