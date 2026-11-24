# مسألة براتو  y'' + lam e^y = 0 ,  y(0) = y(1) = 0 : الإطلاق يكشف حلين
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

lam = 1.0
rhs = lambda x, u: [u[1], -lam * np.exp(u[0])]
F = lambda s: solve_ivp(rhs, [0, 1], [0, s], rtol=1e-10, atol=1e-12).y[0, -1]
S = np.linspace(0, 14, 281)
Fs = np.array([F(s) for s in S])
roots = [brentq(F, S[i], S[i + 1]) for i in range(len(S) - 1) if Fs[i] * Fs[i + 1] < 0]
# الحل الدقيق: y = -2 ln[cosh((x - 1/2) th/2) / cosh(th/4)]
# حيث th جذر للمعادلة  th = sqrt(2 lam) cosh(th/4)
ths = [brentq(lambda t: t - np.sqrt(2 * lam) * np.cosh(t / 4), a, b) for a, b in [(0.1, 4), (4, 20)]]
for s, th in zip(roots, ths):
    print(f"root s = {s:.6f}   exact y'(0) = {th * np.tanh(th / 4):.6f}   max y = {2 * np.log(np.cosh(th / 4)):.6f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.4))
a1.plot(S, Fs); a1.axhline(0, color="k", lw=0.6); a1.plot(roots, [0, 0], "o", color="C3", ms=6)
a1.set_xlabel("$s=y'(0)$"); a1.set_ylabel("$F(s)=y(1;s)$"); a1.set_ylim(-2.5, 2.5)
x = np.linspace(0, 1, 200)
for s, name in zip(roots, ["lower", "upper"]):
    y = solve_ivp(rhs, [0, 1], [0, s], t_eval=x, rtol=1e-10).y[0]
    a2.plot(x, y, label=f"{name} solution")
a2.set_xlabel("$x$"); a2.set_ylabel("$y$"); a2.legend(fontsize=9)
plt.tight_layout(); plt.show()
