# الفصل 11، التمرين 19: صور الطور للنظام x' = [[alpha, 1], [-1, alpha]] x
# لثلاث قيم alpha = -0.3, 0, 0.3 في شكل واحد بثلاث لوحات
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
X, Y = np.meshgrid(np.linspace(-2, 2, 25), np.linspace(-2, 2, 25))
fig, axes = plt.subplots(1, 3, figsize=(11, 3.6))
for ax, alpha in zip(axes, [-0.3, 0.0, 0.3]):
    A = np.array([[alpha, 1.0], [-1.0, alpha]])
    ax.streamplot(X, Y, A[0, 0] * X + A[0, 1] * Y, A[1, 0] * X + A[1, 1] * Y,
                  color="0.7", density=1.0, linewidth=0.6)
    sol = solve_ivp(lambda t, u: A @ u, [0, 12], [1.0, 0.0], rtol=1e-9, max_step=0.05)
    ax.plot(sol.y[0], sol.y[1], "C3", lw=1.6)
    lam = np.linalg.eigvals(A)
    kind = "stable spiral" if alpha < 0 else ("center" if alpha == 0 else "unstable spiral")
    ax.set_title(rf"$\alpha={alpha}$: {kind}", fontsize=10)
    ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.set_aspect("equal")
    print(f"alpha = {alpha:5.2f}: eigenvalues {np.round(lam, 3)} -> {kind}")
plt.tight_layout()
plt.savefig(os.path.join(HERE, "ex19.png"), dpi=120)
