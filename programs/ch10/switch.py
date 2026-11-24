# مصدر يعمل ثم يُفصل: y' + y = 1 - u(t-1) (مسألة الفصل 2 بلغة لابلاس)
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

t, s = sp.symbols('t s', positive=True)
Y = (1 - sp.exp(-s)) / (s * (s + 1))
y = sp.inverse_laplace_transform(Y, s, t)
print("y(t) =", y)
f = sp.lambdify(t, y.rewrite(sp.Piecewise), "numpy")
T = np.linspace(0, 5, 500)
plt.plot(T, f(T), label="$y(t)$")
plt.plot(T, np.where(T < 1, 1, 0), "--", label="input $1-u(t-1)$")
plt.xlabel("$t$"); plt.legend()
plt.show()
