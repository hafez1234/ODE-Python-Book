# y'' + 4y = 1 - u(t - a) من السكون: قوة ثابتة مدتها a ثم تزول
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

t, s = sp.symbols('t s', positive=True)
Y = (1 - sp.exp(-sp.pi * s)) / (s * (s**2 + 4))
print("partial fractions:", sp.apart(1 / (s * (s**2 + 4)), s))
print("y(t) =", sp.simplify(sp.inverse_laplace_transform(Y, s, t)))

T = np.linspace(0, 10, 1001)
for a in [np.pi, np.pi / 2]:
    rhs = lambda x, u: [u[1], (1.0 if x < a else 0.0) - 4 * u[0]]
    sol = solve_ivp(rhs, [0, 10], [0, 0], t_eval=T, max_step=1e-3, rtol=1e-10, atol=1e-12)
    h = lambda x: (1 - np.cos(2 * x)) / 4
    y = h(T) - h(T - a) * (T >= a)                        # الحل بلابلاس
    print(f"a = {a:.4f}: max |numeric - Laplace| = {np.abs(sol.y[0] - y).max():.1e},"
          f"  amplitude after the force = {np.abs(y[T > a]).max():.4f}")
    plt.plot(T, y, label=f"force lasts $a={a / np.pi:g}\\pi$")
plt.axhline(0, color="k", lw=0.6)
plt.xlabel("$t$"); plt.ylabel("$y$"); plt.legend()
plt.show()
