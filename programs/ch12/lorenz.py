# نظام لورنز (1963): الجاذب الغريب والحساسية للشروط الابتدائية
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

sigma, rho, beta = 10.0, 28.0, 8 / 3
f = lambda t, u: [sigma * (u[1] - u[0]), u[0] * (rho - u[2]) - u[1], u[0] * u[1] - beta * u[2]]
q = np.sqrt(beta * (rho - 1))
J = lambda x, y, z: np.array([[-sigma, sigma, 0], [rho - z, -1, -x], [y, x, -beta]])
print(f"C+- = (+-{q:.4f}, +-{q:.4f}, {rho - 1:.0f})")
lam0 = np.real_if_close(np.linalg.eigvals(J(0, 0, 0)))
print("eigenvalues at origin:", np.round(lam0, 4))
print("eigenvalues at C+    :", np.round(np.linalg.eigvals(J(q, q, rho - 1)), 4))
print(f"Hopf value rho_H = {sigma * (sigma + beta + 3) / (sigma - beta - 1):.4f}")

t = np.linspace(0, 40, 40001)
opts = dict(t_eval=t, method="DOP853", rtol=1e-12, atol=1e-12)
p0 = solve_ivp(f, [0, 30], [1, 1, 1], rtol=1e-12, atol=1e-12).y[:, -1]   # نقطة على الجاذب
u = solve_ivp(f, [0, 40], p0, **opts).y
w = solve_ivp(f, [0, 40], p0 + [1e-8, 0, 0], **opts).y               # فرق 10^-8 فقط
d = np.linalg.norm(u - w, axis=0)
m = (d > 1e-7) & (t < t[np.argmax(d > 1)])                           # مرحلة النمو الأسي
slope = np.polyfit(t[m], np.log(d[m]), 1)[0]
print(f"start {np.round(p0, 3)}")
print(f"separation grows like exp({slope:.2f} t);  |delta| > 1 first at t = {t[np.argmax(d > 1)]:.1f}")

fig = plt.figure(figsize=(10, 4.2))
ax = fig.add_subplot(1, 2, 1, projection="3d")
ax.plot(*u, lw=0.35, color="C0"); ax.view_init(18, -60)
ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_zlabel("$z$")
a2 = fig.add_subplot(2, 2, 2); a3 = fig.add_subplot(2, 2, 4)
a2.plot(t, u[0], lw=1); a2.plot(t, w[0], lw=1, ls="--"); a2.set_xlim(0, 40); a2.set_ylabel("$x(t)$")
a3.semilogy(t, d, lw=1, color="C3"); a3.set_xlim(0, 40); a3.set_xlabel("$t$"); a3.set_ylabel("separation")
plt.tight_layout(); plt.show()
