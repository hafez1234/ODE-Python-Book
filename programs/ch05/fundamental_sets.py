# مجموعتان أساسيتان مختلفتان للمعادلة y'' - 4y = 0 وحل مسألة قيمة ابتدائية
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

x = sp.symbols('x')
y = sp.Function('y')
ode = sp.Eq(y(x).diff(x, 2) - 4 * y(x), 0)
print("general :", sp.dsolve(ode))
print("IVP     :", sp.dsolve(ode, ics={y(0): 1, y(x).diff(x).subs(x, 0): 0}))

X = np.linspace(-1.2, 1.2, 300)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 3.2), sharey=True)
a1.plot(X, np.exp(2 * X), label="$e^{2x}$"); a1.plot(X, np.exp(-2 * X), label="$e^{-2x}$")
a1.set_title("fundamental set 1"); a1.legend(); a1.set_xlabel("$x$")
a2.plot(X, np.cosh(2 * X), label=r"$\cosh 2x$"); a2.plot(X, np.sinh(2 * X), label=r"$\sinh 2x$")
a2.set_title("fundamental set 2"); a2.legend(); a2.set_xlabel("$x$")
a1.set_ylim(-6, 11)
plt.tight_layout(); plt.show()
