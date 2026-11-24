# معادلة جاسئة: y' = -50 (y - cos t), y(0) = 0
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

lam = 50.0
f = lambda t, y: -lam * (y - np.cos(t))

def euler(h, T=1.0):
    t, y = [0.0], [0.0]
    while t[-1] < T - 1e-12:
        y.append(y[-1] + h * f(t[-1], y[-1]))
        t.append(t[-1] + h)
    return np.array(t), np.array(y)

for h in [0.05, 0.03, 0.01]:
    print(f"Euler h = {h}: h*lambda = {h*lam:.1f}, |y(1)| = {abs(euler(h)[1][-1]):.3g}")
for method in ["RK45", "BDF"]:
    s = solve_ivp(f, [0, 10], [0.0], method=method, rtol=1e-6)
    print(f"solve_ivp {method}: {s.nfev} function evaluations")

fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.2))
for h, col in [(0.05, "C3"), (0.03, "C1"), (0.01, "C2")]:
    t, y = euler(h)
    ax[0].plot(t, y, "o-", ms=3, lw=1, color=col, label=f"Euler h = {h}")
ref = solve_ivp(f, [0, 1], [0.0], method="BDF", rtol=1e-9, dense_output=True)
tt = np.linspace(0, 1, 300)
ax[0].plot(tt, ref.sol(tt)[0], "k", lw=2, label="accurate")
ax[0].set_ylim(-2, 3); ax[0].set_xlabel("$t$"); ax[0].legend(fontsize=8)
s1 = solve_ivp(f, [0, 10], [0.0], method="RK45", rtol=1e-6)
s2 = solve_ivp(f, [0, 10], [0.0], method="BDF", rtol=1e-6)
ax[1].plot(s1.t[:-1], np.diff(s1.t), label="RK45 step size")
ax[1].plot(s2.t[:-1], np.diff(s2.t), label="BDF step size")
ax[1].set_yscale("log"); ax[1].set_xlabel("$t$"); ax[1].legend(fontsize=8)
plt.tight_layout(); plt.show()
