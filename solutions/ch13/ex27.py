# الفصل 13، التمرين 27: أول قيمة ذاتية لمسألة روبن  y'' + lam y = 0 , y(0) = 0 , y'(1) + y(1) = 0
# بإدخال lam وسيطاً مجهولاً p في solve_bvp مع شرط التقييس y'(0) = 1
import numpy as np
from scipy.integrate import solve_bvp
from scipy.optimize import brentq

x = np.linspace(0, 1, 21)
fun = lambda s, u, p: np.vstack([u[1], -p[0] * u[0]])
bc = lambda ua, ub, p: np.array([ua[0], ua[1] - 1.0, ub[1] + ub[0]])   # ثلاثة شروط: وسيط واحد مجهول
guess = np.vstack([np.sin(2 * x) / 2, np.cos(2 * x)])
sol = solve_bvp(fun, bc, x, guess, p=[4.0], tol=1e-8, max_nodes=100000)
k1 = brentq(lambda k: np.tan(k) + k, 1.8, 2.5)
print(f"status {sol.status}: lambda_1 = {sol.p[0]:.6f},  from tan k = -k: {k1**2:.6f}")
# تخمين بنمط ذي صفر داخلي يقود إلى القيمة الثانية
guess2 = np.vstack([np.sin(5 * x) / 5, np.cos(5 * x)])
sol2 = solve_bvp(fun, bc, x, guess2, p=[24.0], tol=1e-8, max_nodes=100000)
k2 = brentq(lambda k: np.tan(k) + k, 4.72, 5.2)
print(f"status {sol2.status}: lambda_2 = {sol2.p[0]:.6f},  from tan k = -k: {k2**2:.6f}")
