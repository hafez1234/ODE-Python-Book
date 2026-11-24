# اختبار التمام وإيجاد دالة الجهد f(x, y) لمعادلة تامة M dx + N dy = 0
import sympy as sp

x = sp.symbols('x')
y = sp.symbols('y', nonzero=True)            # نستبعد y = 0 لتبسيط التكاملات

def solve_exact(M, N):
    if sp.simplify(sp.diff(M, y) - sp.diff(N, x)) != 0:
        return None                               # المعادلة ليست تامة
    f = sp.integrate(M, x)                        # f = تكامل M بالنسبة لـ x
    g_prime = sp.simplify(N - sp.diff(f, y))      # g'(y) = N - df/dy
    return sp.simplify(f + sp.integrate(g_prime, y))

examples = [
    (2*x*y + 3, x**2 - 1),
    (sp.exp(2*y) - y*sp.cos(x*y), 2*x*sp.exp(2*y) - x*sp.cos(x*y) + 2*y),
    (sp.cos(x)*sp.sin(x) - x*y**2, y*(1 - x**2)),
    (y**2 + y, -x),
]
for M, N in examples:
    f = solve_exact(M, N)
    print("not exact" if f is None else f"f(x, y) = {f} = C")
