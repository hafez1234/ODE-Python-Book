# التمرين 7.18: حل خاص للمعادلة (D^2+1) y = x^2 sin x بالدالة particular
# ثم المقارنة بـ dsolve : الفرق يجب أن يكون حلاً للمتجانسة
import sympy as sp

x = sp.symbols('x', real=True)
D = sp.symbols('D')

def particular(f, a, P):
    g = sp.expand(f.subs(D, D + a))                   # مبرهنة الإزاحة
    k = 0
    while g.subs(D, 0) == 0:                          # حالة استثنائية
        g = sp.expand(sp.cancel(g / D)); k += 1
    m = sp.degree(P, x)
    series = sp.series(1 / g, D, 0, m + 1).removeO()
    u = sum(sp.expand(c) * P.diff(x, int(j)) for (j,), c in sp.Poly(series, D).terms())
    for _ in range(k):
        u = sp.integrate(u, x)
    return sp.expand(sp.exp(a * x) * u)

yp = sp.simplify(sp.im(sp.expand_complex(particular(D**2 + 1, sp.I, x**2))))
print("operator engine: y_p =", sp.expand(yp))
print("check:", sp.simplify(yp.diff(x, 2) + yp - x**2 * sp.sin(x)))

y = sp.Function('y')
ds = sp.dsolve(y(x).diff(x, 2) + y(x) - x**2 * sp.sin(x)).rhs
print("dsolve:", ds)
diff = sp.simplify(ds.subs({sp.Symbol('C1'): 0, sp.Symbol('C2'): 0}) - yp)
print("difference (should solve y''+y=0):", diff, "->", sp.simplify(diff.diff(x, 2) + diff))
