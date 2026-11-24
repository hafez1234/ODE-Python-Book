# خزانان متصلان: كمية الملح x(t) في A و y(t) في B
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

t = sp.symbols('t')
x, y = sp.Function('x'), sp.Function('y')
eqs = [sp.Eq(x(t).diff(t), sp.Rational(6, 5) - sp.Rational(8, 100) * x(t) + sp.Rational(2, 100) * y(t)),
       sp.Eq(y(t).diff(t), sp.Rational(8, 100) * x(t) - sp.Rational(8, 100) * y(t))]
sol = sp.dsolve(eqs, [x(t), y(t)], ics={x(0): 0, y(0): 0})
for s in sol:
    print(s)

X = sp.lambdify(t, sol[0].rhs); Y = sp.lambdify(t, sol[1].rhs)
T = np.linspace(0, 120, 400)
t90 = sp.nsolve(sol[1].rhs - 18, t, 40)
print(f"tank B reaches 90% of steady state (18 kg) at t = {float(t90):.1f} min")
plt.plot(T, X(T), label="tank A"); plt.plot(T, Y(T), "--", label="tank B")
plt.axhline(20, color="gray", lw=1, ls=":")
plt.xlabel("$t$ (min)"); plt.ylabel("salt (kg)"); plt.legend()
plt.show()
