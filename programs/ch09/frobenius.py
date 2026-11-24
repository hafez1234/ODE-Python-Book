# طريقة فروبينيوس للمعادلة 2x y'' + y' + y = 0
import sympy as sp

x, r = sp.symbols('x r')
p0, q0 = sp.Rational(1, 2), 0                  # x p(x) و x^2 q(x) عند x = 0
roots = sp.solve(r * (r - 1) + p0 * r + q0, r)
print("indicial roots:", roots)

for r0 in roots:
    a = [sp.Integer(1)]
    for n in range(1, 7):
        a.append(-a[-1] / ((n + r0) * (2 * n + 2 * r0 - 1)))    # علاقة التكرار
    y = sum(c * x**(k + r0) for k, c in enumerate(a))
    print(f"r = {r0}:  y = {y}")

exact1 = sp.series(sp.cos(sp.sqrt(2 * x)), x, 0, 7).removeO()
exact2 = sp.series(sp.sin(sp.sqrt(2 * x)) / sp.sqrt(2), x, 0, 7).removeO()
print("cos(sqrt(2x)) =", exact1)
print("sin(sqrt(2x))/sqrt(2) =", sp.expand(exact2))
