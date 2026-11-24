# معادلة برنولي: x y' + y = x^2 y^2  والمعادلة اللوجستية كحالة خاصة
import sympy as sp

x, t = sp.symbols('x t')
y = sp.Function('y')
ode = sp.Eq(x * y(x).diff(x) + y(x), x**2 * y(x)**2)
print("hint :", sp.classify_ode(ode)[0])
print("sol  :", sp.dsolve(ode, hint="Bernoulli"))

r, K, P0 = sp.symbols('r K P_0', positive=True)
P = sp.Function('P')
logistic = sp.Eq(P(t).diff(t), r * P(t) * (1 - P(t) / K))
print("logistic:", sp.simplify(sp.dsolve(logistic, ics={P(0): P0}).rhs))
