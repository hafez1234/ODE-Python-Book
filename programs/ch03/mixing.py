# مسائل الخلط: حجم ثابت وحجم متغير
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

t = sp.symbols('t', nonnegative=True)
A = sp.Function('A')
# (1) حجم ثابت 1000 لتر: A' = 10*0.1 - 10*A/1000, A(0) = 50
sol1 = sp.dsolve(sp.Eq(A(t).diff(t), 1 - A(t) / 100), ics={A(0): 50}).rhs
# (2) حجم متغير V = 100 + 2t : A' = 6*0.2 - 4*A/(100 + 2t), A(0) = 0
sol2 = sp.simplify(sp.dsolve(sp.Eq(A(t).diff(t), sp.Rational(6, 5) - 4*A(t)/(100 + 2*t)),
                             ics={A(0): 0}).rhs)
print("constant volume:", sol1)
print("variable volume:", sol2)
t_full = 150                                   # يمتلئ الخزان (400 لتر) بعد 150 دقيقة
print(f"salt when tank is full: {float(sol2.subs(t, t_full)):.2f} kg,"
      f" concentration {float(sol2.subs(t, t_full)) / 400:.4f} kg/L")

T = np.linspace(0, 500, 400)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 3.2))
a1.plot(T, sp.lambdify(t, sol1)(T)); a1.axhline(100, ls=":", color="C3")
a1.set_title("constant volume"); a1.set_xlabel("$t$ (min)"); a1.set_ylabel("$A$ (kg)")
T2 = np.linspace(0, t_full, 300)
a2.plot(T2, sp.lambdify(t, sol2)(T2) / (100 + 2 * T2), color="C1")
a2.axhline(0.2, ls=":", color="C3")
a2.set_title("variable volume: concentration"); a2.set_xlabel("$t$ (min)")
a2.set_ylabel("kg/L")
plt.tight_layout(); plt.show()
