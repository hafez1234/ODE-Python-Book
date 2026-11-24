# حل المعادلة الخطية y' + p(x) y = q(x) بصيغة عامل التكامل
import sympy as sp

x, C = sp.symbols('x C')

def solve_linear(p, q):
    mu = sp.exp(sp.integrate(p, x))              # عامل التكامل
    mu = sp.simplify(mu)
    y = (sp.integrate(sp.expand(mu * q), x) + C) / mu
    return mu, sp.expand(sp.simplify(y))

for p, q in [(-3, 6), (-4/x, x**5*sp.exp(x)), (1, x), (2*x, x)]:
    mu, y = solve_linear(p, q)
    print(f"p = {p}, q = {q}:   mu = {mu},   y = {y}")
