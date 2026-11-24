# الاهتزاز المخمَّد: أثر نسبة التخميد zeta على الحركة والطاقة
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

w0 = 2 * np.pi                          # تردد طبيعي: دورة واحدة في الثانية
t = np.linspace(0, 3, 900)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.3))
for z in [0.05, 0.2, 1.0, 2.0]:
    rhs = lambda t, u: [u[1], -2 * z * w0 * u[1] - w0**2 * u[0]]
    s = solve_ivp(rhs, [0, 3], [1, 0], t_eval=t, rtol=1e-9, atol=1e-11)
    E = 0.5 * s.y[1]**2 + 0.5 * w0**2 * s.y[0]**2          # الطاقة لكل وحدة كتلة
    a1.plot(t, s.y[0], label=rf"$\zeta={z}$")
    a2.semilogy(t, E / E[0])
a1.set_xlabel("$t$"); a1.set_ylabel("$x$"); a1.legend(fontsize=9, ncol=2, loc="lower right")
a2.set_xlabel("$t$"); a2.set_ylabel("$E/E_0$"); a2.set_ylim(1e-6, 1.5)

# التناقص اللوغاريتمي للحالة zeta = 0.05
z = 0.05
print(f"zeta = {z}: log decrement = {2*np.pi*z/np.sqrt(1-z**2):.4f},"
      f"  amplitude ratio per cycle = {np.exp(-2*np.pi*z/np.sqrt(1-z**2)):.4f}")
plt.tight_layout(); plt.show()
