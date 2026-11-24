# ترخيم عارضة بسيطة الارتكاز تحت حمل منتظم:  EI y'''' = w
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

x, L, w, EI = sp.symbols('x L w EI', positive=True)
y = sp.Function('y')
sol = sp.dsolve(EI * y(x).diff(x, 4) - w, ics={y(0): 0, y(L): 0,
                y(x).diff(x, 2).subs(x, 0): 0, y(x).diff(x, 2).subs(x, L): 0})
Y = sp.factor(sol.rhs)
print("y(x) =", Y)
print("y(L/2) =", sp.simplify(Y.subs(x, L / 2)))

vals = {L: 4.0, w: 5e3, EI: 200e9 * 8e-6}     # فولاذ: E = 200 GPa ، I = 8e-6 m^4
f = sp.lambdify(x, Y.subs(vals))
print(f"max deflection = {1000 * f(2.0):.2f} mm")
X = np.linspace(0, 4, 200)
plt.plot(X, -1000 * f(X))
plt.fill_between([0, 4], 0.5, 1.5, color="C1", alpha=0.25)            # الحمل
plt.plot([0, 4], [0, 0], "k:", lw=0.8)
plt.plot([0], [0], "k^", ms=12); plt.plot([4], [0], "k^", ms=12)
plt.xlabel("$x$ (m)"); plt.ylabel("deflection (mm)")
plt.show()
