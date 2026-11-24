# محرّك المؤثرات: 1/f(D) [e^{ax} P(x)] = e^{ax} * 1/f(D+a) [P(x)]  مع الحالات الاستثنائية
import sympy as sp

x = sp.symbols('x', real=True)
D = sp.symbols('D')

def particular(f, a, P):
    """y_p of f(D) y = e^{ax} P(x),  P a polynomial;  a may be complex"""
    g = sp.expand(f.subs(D, D + a))                   # مبرهنة الإزاحة
    k = 0
    while g.subs(D, 0) == 0:                          # حالة استثنائية: نُخرج العامل D
        g = sp.expand(sp.cancel(g / D)); k += 1
    m = sp.degree(P, x)
    series = sp.series(1 / g, D, 0, m + 1).removeO()  # متسلسلة قوى حتى D^m
    u = sum(sp.expand(c) * P.diff(x, int(j)) for (j,), c in sp.Poly(series, D).terms())
    for _ in range(k):                                # نكامل k مرة
        u = sp.integrate(u, x)
    return sp.expand(sp.exp(a * x) * u)

def real_part(expr, part):
    e = sp.expand_complex(expr)
    return sp.simplify(sp.re(e) if part == "cos" else sp.im(e))

I = sp.I
cases = [
    ("(D^2+4D+4) y = 4x^2",       D**2 + 4*D + 4,  0,  4 * x**2,  None),
    ("(D^2-3D+2) y = 3e^{2x}",    D**2 - 3*D + 2,  2,  3,         None),
    ("(D^2+3D+2) y = sin x",      D**2 + 3*D + 2,  I,  1,         "sin"),
    ("(D^2+4) y = cos 2x",        D**2 + 4,        2*I, 1,        "cos"),
    ("(D^2+2D+2) y = x^2 e^{-x}", D**2 + 2*D + 2,  -1, x**2,      None),
    ("(D^2+1) y = x sin x",       D**2 + 1,        I,  x,         "sin"),
]
for name, f, a, P, part in cases:
    yp = particular(f, a, sp.sympify(P))
    if part:
        yp = real_part(yp, part)
    print(f"{name:28s} y_p = {sp.simplify(yp)}")
