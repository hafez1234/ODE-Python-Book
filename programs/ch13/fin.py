# زعنفة تبريد من الألمنيوم:  theta'' = m^2 theta ,  theta(0) = theta_b ,  theta'(L) = 0
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_bvp

h, k, D, L = 25.0, 200.0, 0.005, 0.10          # W/m^2K ، W/mK ، m ، m
Tb, Tinf = 100.0, 25.0                         # درجة مئوية
P, A = np.pi * D, np.pi * D**2 / 4             # المحيط ومساحة المقطع
m = np.sqrt(h * P / (k * A))
print(f"m = {m:.3f} 1/m,  mL = {m * L:.3f}")
fun = lambda x, u: np.vstack([u[1], m**2 * u[0]])
bc = lambda ua, ub: np.array([ua[0] - (Tb - Tinf), ub[1]])
x = np.linspace(0, L, 21)
sol = solve_bvp(fun, bc, x, np.vstack([np.full_like(x, Tb - Tinf), np.zeros_like(x)]), tol=1e-8)
xx = np.linspace(0, L, 200)
exact = (Tb - Tinf) * np.cosh(m * (L - xx)) / np.cosh(m * L)
print(f"max |solve_bvp - exact| = {np.max(np.abs(sol.sol(xx)[0] - exact)):.2e} K")
print(f"tip temperature = {Tinf + exact[-1]:.2f} C")
q = np.sqrt(h * P * k * A) * (Tb - Tinf) * np.tanh(m * L)
print(f"heat rate q = {q:.3f} W,  efficiency tanh(mL)/(mL) = {np.tanh(m * L) / (m * L):.4f}")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.3))
a1.plot(100 * xx, Tinf + exact, label="exact"); xs = np.linspace(0, L, 11)
a1.plot(100 * xs, Tinf + sol.sol(xs)[0], "o", ms=5, label="solve_bvp")
a1.set_xlabel("distance from base (cm)"); a1.set_ylabel(r"$T$ ($^\circ$C)"); a1.legend(fontsize=9)
mL = np.linspace(0.01, 5, 300)
a2.plot(mL, np.tanh(mL) / mL); a2.plot(m * L, np.tanh(m * L) / (m * L), "o", color="C3")
a2.set_xlabel("$mL$"); a2.set_ylabel("fin efficiency")
plt.tight_layout(); plt.show()
