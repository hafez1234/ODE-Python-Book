# حل ضمني لمعادلة قابلة للفصل ورسمه بالمنحنيات الكنتورية
# y' = (3x^2 + 4x + 2) / (2(y - 1)),  y(0) = -1
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

x = sp.symbols('x')
y = sp.Function('y')
ode = sp.Eq(y(x).diff(x), (3*x**2 + 4*x + 2) / (2*(y(x) - 1)))
print(sp.dsolve(ode, ics={y(0): -1}))

X, Y = np.meshgrid(np.linspace(-3, 3, 400), np.linspace(-4, 6, 400))
G = Y**2 - 2*Y - (X**3 + 2*X**2 + 2*X)          # الحل الضمني G(x, y) = C
plt.contour(X, Y, G, levels=np.arange(-12, 30, 3), colors="0.7", linewidths=0.8)
plt.contour(X, Y, G, levels=[3], colors="C1", linewidths=1.2, linestyles="--")
xs = np.linspace(-2, 3, 400)
plt.plot(xs, 1 - np.sqrt(xs**3 + 2*xs**2 + 2*xs + 4), color="C1", lw=2.8)  # الفرع الذي يحقق الشرط
plt.plot(0, -1, "o", color="C3", ms=7)
plt.axvline(-2, color="C3", ls=":", lw=1.2)
plt.xlabel("$x$"); plt.ylabel("$y$")
plt.show()
