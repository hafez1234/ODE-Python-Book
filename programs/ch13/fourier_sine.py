# التوسيع بالدوال الذاتية (متسلسلة فورييه الجيبية) على [0, 1]
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 1, 1000)
def partial(b, N):                                   # مجموع أول N حد
    return sum(b(n) * np.sin(n * np.pi * x) for n in range(1, N + 1))
b_par = lambda n: 4 * (1 - (-1)**n) / (n * np.pi)**3  # f(x) = x(1-x)
b_one = lambda n: 2 * (1 - (-1)**n) / (n * np.pi)     # f(x) = 1
for N in [1, 3, 9]:
    err = np.max(np.abs(partial(b_par, N) - x * (1 - x)))
    print(f"x(1-x): N = {N}: max error = {err:.2e}")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.3))
a1.plot(x, x * (1 - x), "k", lw=3, alpha=0.25, label="$x(1-x)$")
a2.plot(x, np.ones_like(x), "k", lw=3, alpha=0.25, label="$1$")
for N, c in [(1, "C0"), (3, "C1"), (15, "C2")]:
    a1.plot(x, partial(b_par, N), c, lw=1.3, label=f"$N={N}$")
    a2.plot(x, partial(b_one, N), c, lw=1.3, label=f"$N={N}$")
mid = partial(b_one, 15)
print(f"f = 1 with N = 15: max of partial sum = {mid.max():.4f}  (Gibbs overshoot)")
for a in (a1, a2):
    a.set_xlabel("$x$"); a.legend(fontsize=8.5, loc="lower center")
a2.set_ylim(-0.1, 1.3)
plt.tight_layout(); plt.show()
