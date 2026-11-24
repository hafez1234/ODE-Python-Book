# الفصل 13، التمرين 26: فرعا مسألة براتو  y'' + lambda e^y = 0 , y(0) = y(1) = 0
# بالدالة solve_bvp مع الاستمرار ، ومقارنة بالحل الدقيق
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_bvp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
x = np.linspace(0, 1, 101)
bc = lambda ua, ub: np.array([ua[0], ub[0]])

def solve(lam, guess):
    fun = lambda s, u: np.vstack([u[1], -lam * np.exp(u[0])])
    return solve_bvp(fun, bc, x, guess, tol=1e-9, max_nodes=100000)

def exact_max(lam):
    # theta = sqrt(2 lam) cosh(theta/4) له جذران لكل lam < lam_c ؛ الأقصى y(1/2)
    g = lambda th: th - np.sqrt(2 * lam) * np.cosh(th / 4)
    th_c = 4.7987                                  # عندها يلتقي الجذران تقريباً
    roots = [brentq(g, 1e-9, th_c), brentq(g, th_c, 30)]
    return [-2 * np.log(1 / np.cosh(th / 4)) for th in roots]

lams = np.linspace(0.1, 3.5, 35)
low, high = [], []
g_low = np.zeros((2, x.size))
g_high = np.vstack([8 * x * (1 - x), 8 - 16 * x])     # تخمين مرتفع
for lam in lams:                                     # الفرع السفلي بالاستمرار
    s = solve(lam, g_low); g_low = s.sol(x); low.append(s.sol(0.5)[0])
for lam in lams[::-1]:                               # الفرع العلوي من اليمين إلى اليسار
    s = solve(lam, g_high); g_high = s.sol(x); high.append(s.sol(0.5)[0])
high = high[::-1]
err = max(max(abs(l - exact_max(L)[0]), abs(h - exact_max(L)[1])) for L, l, h in zip(lams, low, high))
print(f"max |numerical - exact| on both branches: {err:.2e}")
for L, l, h in list(zip(lams, low, high))[::6]:
    print(f"lambda = {L:.2f}: lower max y = {l:.5f}, upper max y = {h:.5f}")
plt.figure(figsize=(6, 3.8))
plt.plot(lams, low, "o-", ms=3, label="lower branch")
plt.plot(lams, high, "s-", ms=3, label="upper branch")
ll = np.linspace(0.05, 3.51, 300)
ex = np.array([exact_max(L) for L in ll])
plt.plot(ll, ex[:, 0], "k--", lw=0.8, label="exact"); plt.plot(ll, ex[:, 1], "k--", lw=0.8)
plt.xlabel(r"$\lambda$"); plt.ylabel(r"$\max y$"); plt.legend(); plt.tight_layout()
plt.savefig(os.path.join(HERE, "ex26.png"), dpi=120)
