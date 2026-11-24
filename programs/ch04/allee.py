# أثر ألي: P' = r P (P/A - 1)(1 - P/K)  — المجتمع الصغير جداً ينقرض
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

r, A, K = 0.5, 20.0, 100.0
f = lambda P: r * P * (P / A - 1) * (1 - P / K)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.3))
P = np.linspace(0, 110, 400)
ax1.plot(P, f(P)); ax1.axhline(0, color="k", lw=0.8)
for pe, st in [(0, True), (A, False), (K, True)]:
    ax1.plot(pe, 0, "o", ms=8, color="C3", mfc="C3" if st else "white", mew=2)
ax1.set_xlabel("$P$"); ax1.set_ylabel("$f(P)$"); ax1.set_title("growth rate")
for P0 in [5, 15, 19, 21, 30, 60, 110]:
    s = solve_ivp(lambda t, y: f(y), [0, 3], [P0], max_step=0.01)
    ax2.plot(s.t, s.y[0], lw=1.5)
ax2.axhline(A, color="C3", ls="--", lw=1); ax2.axhline(K, color="C2", ls="--", lw=1)
ax2.set_xlabel("$t$"); ax2.set_ylabel("$P$"); ax2.set_title("populations")
plt.tight_layout(); plt.show()
print("threshold A =", A, " carrying capacity K =", K)
