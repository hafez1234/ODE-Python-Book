# معادلة ريكاتي y' = 1 + x^2 - 2xy + y^2 مع الحل المعلوم y1 = x
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

x, C = sp.symbols('x C')
Y = x + 1 / (C - x)                               # الحل العام الناتج
print("check:", sp.simplify(Y.diff(x) - (1 + x**2 - 2*x*Y + Y**2)))

X = np.linspace(-3, 3, 800)
for c in [-2, -1, 0, 1, 2]:
    with np.errstate(divide="ignore"):
        v = X + 1 / (c - X)
    v[np.abs(v) > 6] = np.nan
    plt.plot(X, v, lw=1.6, label=f"C = {c}")
plt.plot(X, X, "k--", lw=2, label="$y_1=x$")
plt.ylim(-5, 5); plt.xlabel("$x$"); plt.ylabel("$y$"); plt.legend(ncol=2, fontsize=9)
plt.show()
