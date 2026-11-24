# المهتز التوافقي الكمي: psi_n = H_n(x) exp(-x^2/2) عند الطاقات E_n = n + 1/2
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from math import factorial, pi, sqrt
from numpy.polynomial.hermite import hermval

x = sp.symbols('x')
for n in range(5):
    H = sp.hermite(n, x)
    res = sp.expand(H.diff(x, 2) - 2 * x * H.diff(x) + 2 * n * H)
    print(f"H{n} = {sp.expand(H)}    residual = {res}")

# جزيء HCl : عدد الموجة للامتصاص 2886 cm^-1
mu = 1.007825 * 34.968853 / (1.007825 + 34.968853) * 1.66054e-27   # الكتلة المختزلة لـ H-35Cl
w = 2 * pi * 2.998e10 * 2886
print(f"HCl: omega = {w:.3e} rad/s, force constant k = mu w^2 = {mu * w**2:.0f} N/m")

X = np.linspace(-4.5, 4.5, 500)
plt.plot(X, X**2 / 2, "k", lw=1)                         # الجهد
for n in range(5):
    c = np.zeros(n + 1); c[n] = 1
    psi = hermval(X, c) * np.exp(-X**2 / 2) / sqrt(2**n * factorial(n) * sqrt(pi))
    plt.axhline(n + 0.5, color="gray", lw=0.6, ls=":")
    plt.plot(X, n + 0.5 + 0.6 * psi)
    plt.text(4.6, n + 0.5, f"$n={n}$", va="center", fontsize=9)
plt.ylim(0, 5.5); plt.xlim(-4.5, 5.4); plt.xlabel(r"$\xi$"); plt.ylabel("energy / wave function")
plt.show()
