# البروسيلاتور:  x' = a - (b+1) x + x^2 y ,  y' = b x - x^2 y  (تفرع هوبف عند b = 1 + a^2)
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

a = 1.0
def rhs(b):
    return lambda t, u: [a - (b + 1) * u[0] + u[0]**2 * u[1], b * u[0] - u[0]**2 * u[1]]
for b in [1.5, 2.0, 3.0]:
    J = np.array([[b - 1, a**2], [-b, -a**2]])
    print(f"b = {b}: eigenvalues at (a, b/a) = {np.round(np.linalg.eigvals(J), 4) + 0}")

fig, axs = plt.subplots(1, 3, figsize=(10, 3.3))
for ax, b in zip(axs[:2], [1.5, 3.0]):
    for u0 in [(a + 0.2, b / a + 0.2), (0.2, 0.5), (3.8, 0.4)]:
        sol = solve_ivp(rhs(b), [0, 60], u0, max_step=0.02)
        ax.plot(sol.y[0], sol.y[1], lw=1.1)
    ax.plot(a, b / a, "ko", ms=4); ax.set_title(f"$b={b}$", fontsize=11)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_xlim(0, 4); ax.set_ylim(0, 5.5)
sol = solve_ivp(rhs(3.0), [0, 60], (1.2, 3.2), rtol=1e-9, atol=1e-11, dense_output=True)
t = np.linspace(0, 40, 2000)
axs[2].plot(t, sol.sol(t)[0], label="$x$"); axs[2].plot(t, sol.sol(t)[1], label="$y$")
axs[2].set_xlabel("$t$"); axs[2].legend(fontsize=9, loc="upper right", ncol=2); axs[2].set_ylim(0, 5.8)
# الدورة والسعة على الدورة الحدية (بعد زوال الأثر الابتدائي)
tt = np.linspace(40, 60, 40001); x = sol.sol(tt)[0]
peaks = tt[1:-1][(x[1:-1] > x[:-2]) & (x[1:-1] > x[2:])]
axs[1].plot(*sol.sol(tt), color="C3", lw=2.2, zorder=4)        # الدورة الحدية نفسها
print(f"b = 3: period = {np.mean(np.diff(peaks)):.3f},  x oscillates between {x.min():.3f} and {x.max():.3f}")
plt.tight_layout(); plt.show()
