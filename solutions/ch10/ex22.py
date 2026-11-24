# التمرين 10.22: y'' + y = sum_{n=0}^{5} (-1)^n u(t - n pi) من السكون (موجة مربعة بتردد الرنين)
import os
import numpy as np
import sympy as sp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

t, s = sp.symbols('t s', positive=True)
G = sum((-1)**n * sp.exp(-n * sp.pi * s) / s for n in range(6))
Y = G / (s**2 + 1)
y = sp.inverse_laplace_transform(Y, s, t)
f = sp.lambdify(t, y.rewrite(sp.Piecewise), "numpy")
# كل خطوة تضيف (-1)^n (1 - cos(t - n pi)) = (-1)^n - cos t
# فتنمو السعة خطوة بعد خطوة، وبعد t = 5 pi يصبح y = -6 cos t (رنين)
T = np.linspace(0, 10 * np.pi, 3000)
Yv = np.array([float(f(x)) for x in T])
print("amplitude after the last switch (t > 5 pi) =", round(float(np.abs(Yv[T > 5 * np.pi + 0.1]).max()), 4))
print("max |y + 6 cos t| for t > 5 pi =", float(np.abs(Yv + 6 * np.cos(T))[T > 5 * np.pi + 0.1].max()))
plt.plot(T, Yv); plt.axvline(5 * np.pi, ls=":", color="gray")
plt.xlabel("$t$"); plt.ylabel("$y$")
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ex22_square_resonance.png"))
