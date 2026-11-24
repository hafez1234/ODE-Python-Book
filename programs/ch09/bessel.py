# دوال بيسل من النوعين وجذورها
import numpy as np
import matplotlib.pyplot as plt
from scipy import special as S

X = np.linspace(0.01, 15, 800)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.3), sharey=True)
for n in range(3):
    a1.plot(X, S.jv(n, X), label=f"$J_{n}$")
    a2.plot(X, S.yv(n, X), label=f"$Y_{n}$")
for ax in (a1, a2):
    ax.axhline(0, color="k", lw=0.6); ax.set_xlabel("$x$"); ax.legend(fontsize=9)
a1.set_ylim(-0.8, 1.05)

print("first zeros of J0:", np.round(S.jn_zeros(0, 5), 4))
print("first zeros of J1:", np.round(S.jn_zeros(1, 5), 4))
xx = np.array([1.0, 2.0, 5.0])
print("J_{1/2}(x) - sqrt(2/(pi x)) sin x =", S.jv(0.5, xx) - np.sqrt(2 / (np.pi * xx)) * np.sin(xx))
m = np.arange(8)
series = np.sum((-1)**m / S.factorial(m)**2 * (2.0 / 2)**(2 * m))          # J0(2) من المتسلسلة
print(f"J0(2): series (8 terms) = {series:.10f},  scipy = {S.j0(2):.10f}")
plt.tight_layout(); plt.show()
