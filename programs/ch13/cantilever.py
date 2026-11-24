# عارضة ظفرية:  EI y'''' = w ,  y(0) = y'(0) = 0 ,  y''(L) = y'''(L) = 0
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_bvp

w, EI, L = 2000.0, 1.6e6, 4.0                  # N/m ، N m^2 ، m
fun = lambda x, u: np.vstack([u[1], u[2], u[3], np.full_like(x, w / EI)])   # u = (y, y', y'', y''')
bc = lambda ua, ub: np.array([ua[0], ua[1], ub[2], ub[3]])   # تثبيت عند 0 وطرف حر عند L
x = np.linspace(0, L, 11)
sol = solve_bvp(fun, bc, x, np.zeros((4, x.size)), tol=1e-10)
xx = np.linspace(0, L, 200)
exact = w * xx**2 * (6 * L**2 - 4 * L * xx + xx**2) / (24 * EI)
print(f"status {sol.status}, max |error| = {np.max(np.abs(sol.sol(xx)[0] - exact)):.2e} m")
tip = sol.sol(L)[0]
print(f"tip deflection = {1000 * tip:.4f} mm   (wL^4/8EI = {1000 * w * L**4 / (8 * EI):.4f} mm)")
M = -EI * sol.sol(xx)[2]                         # عزم الانحناء M = -EI y'' (اصطلاح الفصل 6)
print(f"bending moment at the wall = {M[0] / 1000:.3f} kN m   (-wL^2/2 = {-w * L**2 / 2000:.3f})")
# المقارنة بالعارضة بسيطة الارتكاز من الفصل 6
ss = w * xx * (L**3 - 2 * L * xx**2 + xx**3) / (24 * EI)
ss_max = 5 * w * L**4 / (384 * EI)
print(f"simply supported: max deflection = {1000 * ss_max:.4f} mm,  ratio = {tip / ss_max:.2f}")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.1))
a1.plot(xx, -1000 * sol.sol(xx)[0], label="cantilever")
a1.plot(xx, -1000 * ss, "--", color="C2", label="simply supported")
a1.set_xlabel("$x$ (m)"); a1.set_ylabel("deflection (mm)"); a1.legend(fontsize=9)
a2.plot(xx, M / 1000, color="C1", label="cantilever")
a2.plot(xx, w * xx * (L - xx) / 2000, "--", color="C2", label="simply supported")
a2.axhline(0, color="0.5", lw=0.8)
a2.set_xlabel("$x$ (m)"); a2.set_ylabel("bending moment (kN m)"); a2.legend(fontsize=9)
plt.tight_layout(); plt.show()
