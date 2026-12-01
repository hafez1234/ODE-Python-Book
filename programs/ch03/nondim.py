# جعل النموذج لا بعدياً: ثلاثة مجتمعات بوسائط مختلفة لها الوسيط اللا بعدي نفسه eta = h / (r K)
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

cases = [(0.5, 1000, 100), (1.2, 400, 96), (0.2, 5000, 200)]      # (r, K, h)
tau = np.linspace(0, 10, 300)                                        # الزمن اللا بعدي
fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 3.3))
curves = []
for r, K, h in cases:
    eta = h / (r * K)
    t = tau / r                                                      # الزمن الفعلي
    s = solve_ivp(lambda t, P: r * P * (1 - P / K) - h, [0, t[-1]], [0.9 * K],
                  t_eval=t, rtol=1e-9)
    print(f"r = {r}, K = {K}, h = {h}:  eta = h/(rK) = {eta:.2f}")
    a1.plot(s.t, s.y[0], label=f"r={r}, K={K}, h={h}")
    a2.plot(r * s.t, s.y[0] / K, lw=4 - len(curves))
    curves.append(s.y[0] / K)
gap = np.ptp(curves, axis=0).max()                                 # أكبر فرق بين المنحنيات
print(f"max difference between the scaled curves = {gap:.1e}")
eta = 0.2
root = np.sqrt(1 - 4 * eta)
print("equilibria x* =", np.round([(1 - root) / 2, (1 + root) / 2], 3))
a1.set_xlabel("$t$"); a1.set_ylabel("$P$"); a1.legend(fontsize=8)
a2.set_xlabel(r"$\tau = r t$"); a2.set_ylabel("$x = P / K$")
plt.tight_layout(); plt.show()
