# صورة الطور للبندول المخمد مع فواصل السروج (المنحنيات المستقرة)
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

b = 0.5
f = lambda t, u: [u[1], -np.sin(u[0]) - b * u[1]]
TH, W = np.meshgrid(np.linspace(-7, 7, 60), np.linspace(-3.2, 3.2, 40))
fig, ax = plt.subplots(figsize=(8.2, 3.9))
ax.streamplot(TH, W, W, -np.sin(TH) - b * W, density=1.3, color="#9DB0C4", linewidth=0.6, arrowsize=0.7)

# المتجه الذاتي المستقر عند السرج (pi, 0): lambda = (-b - sqrt(b^2+4))/2
lam_s = (-b - np.sqrt(b**2 + 4)) / 2
v = np.array([1, lam_s]) / np.hypot(1, lam_s)
for x0 in [-np.pi, np.pi]:
    for s in [1, -1]:
        out = lambda t, u: abs(u[1]) - 3.5                   # نتوقف حين يخرج من الإطار
        out.terminal = True
        sol = solve_ivp(f, [0, -30], [x0 + 1e-6 * s * v[0], 1e-6 * s * v[1]], events=out, max_step=0.01)
        ax.plot(sol.y[0], sol.y[1], color="C3", lw=1.6)    # الفاصل: نزمن سالب
# مسار واحد ينطلق بسرعة كبيرة فيدور مرة ثم يستقر في البئر التالية
sol = solve_ivp(f, [0, 40], [-6.0, 3.0], max_step=0.01)
ax.plot(sol.y[0], sol.y[1], color="C1", lw=1.8)
print(f"start (-6, 3) ends near theta = {sol.y[0, -1]:.4f} = {sol.y[0, -1] / np.pi:.3f} pi")
for k in range(-2, 3):
    ax.plot(k * np.pi, 0, "o", ms=6, color="k" if k % 2 == 0 else "white", mec="k")
ax.set_xlim(-7, 7); ax.set_ylim(-3.2, 3.2)
ax.set_xticks(np.arange(-2, 3) * np.pi)
ax.set_xticklabels([r"$-2\pi$", r"$-\pi$", "0", r"$\pi$", r"$2\pi$"])
ax.set_xlabel(r"$\theta$"); ax.set_ylabel(r"$\omega$")
plt.tight_layout(); plt.show()
