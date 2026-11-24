# التمرين 0.12: حل y' = -2y ، y(0) = 3 عددياً على [0, 5]
# ورسم الخطأ على مقياس لوغاريتمي لقيمتين مختلفتين للوسيط rtol
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
t = np.linspace(0, 5, 200)
exact = 3 * np.exp(-2 * t)
for rtol in [1e-3, 1e-8]:
    sol = solve_ivp(lambda t, y: -2 * y, [0, 5], [3.0], t_eval=t,
                    rtol=rtol, atol=rtol * 1e-2)
    err = np.abs(sol.y[0] - exact)
    plt.semilogy(t[1:], err[1:], label=f"rtol = {rtol:g}")
    print(f"rtol = {rtol:g}: max error = {err.max():.2e}, "
          f"function evaluations = {sol.nfev}")
plt.xlabel("$t$"); plt.ylabel("absolute error"); plt.legend()
plt.savefig(os.path.join(HERE, "ex12.png"), dpi=120)
