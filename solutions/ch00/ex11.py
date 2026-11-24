# التمرين 0.11: حل y' = y + t مع y(0) = 1 بـ dsolve والتحقق بـ checkodesol
import sympy as sp

t = sp.symbols('t')
y = sp.Function('y')
ode = sp.Eq(y(t).diff(t), y(t) + t)
sol = sp.dsolve(ode, ics={y(0): 1})
print("solution:", sol)                   # y = 2 e^t - t - 1
print("check   :", sp.checkodesol(ode, sol))
