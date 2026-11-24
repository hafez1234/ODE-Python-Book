# التنافس بين نوعين:  x' = x(3 - x - 2y) ,  y' = y(2 - x - y)
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

f = lambda t, u: [u[0] * (3 - u[0] - 2 * u[1]), u[1] * (2 - u[0] - u[1])]
def J(x, y):
    return np.array([[3 - 2 * x - 2 * y, -2 * x], [-y, 2 - x - 2 * y]])
for p in [(0, 0), (3, 0), (0, 2), (1, 1)]:
    print(p, "eigenvalues:", np.round(np.real_if_close(np.linalg.eigvals(J(*p))), 4))

fig, ax = plt.subplots(figsize=(5.6, 4.4))
X, Y = np.meshgrid(np.linspace(0, 3.5, 40), np.linspace(0, 2.6, 40))
U, W = f(0, [X, Y])
ax.streamplot(X, Y, U, W, density=1.1, color="#9DB0C4", linewidth=0.6, arrowsize=0.7)
x = np.linspace(0, 3.5, 2)
ax.plot(x, (3 - x) / 2, "--", color="C0", lw=1.2, label="$x$-nullcline")
ax.plot(x, 2 - x, "--", color="C1", lw=1.2, label="$y$-nullcline")
# الفاصل: المنحنى المستقر للسرج (1,1) نحصل عليه بالتكامل في زمن سالب
lam, vec = np.linalg.eig(J(1, 1))
lam, vec = np.real_if_close(lam), np.real_if_close(vec)
vs = vec[:, np.argmin(lam)]
for s in [1, -1]:
    sol = solve_ivp(f, [0, -14], [1 + 1e-6 * s * vs[0], 1 + 1e-6 * s * vs[1]], max_step=0.02)
    keep = (sol.y[0] > -0.01) & (sol.y[1] < 2.6) & (sol.y[0] < 3.5)
    ax.plot(sol.y[0][keep], sol.y[1][keep], color="C3", lw=2, label="separatrix" if s == 1 else None)
for p, st in [((0, 0), "white"), ((3, 0), "k"), ((0, 2), "k"), ((1, 1), "white")]:
    ax.plot(*p, "o", ms=7, color=st, mec="k", zorder=5, clip_on=False)
for u0 in [(0.3, 1.5), (1.5, 0.3)]:           # بدايتان قريبتان من القطر
    s = solve_ivp(f, [0, 20], u0, max_step=0.05)
    ax.plot(s.y[0], s.y[1], color="C2", lw=1.6)
    print(f"start {u0} -> ({s.y[0, -1]:.3f}, {s.y[1, -1]:.3f})")
ax.set_xlim(0, 3.5); ax.set_ylim(0, 2.6)
ax.set_xlabel("species $x$"); ax.set_ylabel("species $y$")
ax.legend(fontsize=9, loc="upper left", bbox_to_anchor=(0.12, 1.0))
plt.tight_layout(); plt.show()
