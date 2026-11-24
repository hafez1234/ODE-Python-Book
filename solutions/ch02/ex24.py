# التمرين 2.24: حالّ للمعادلات التامة يبحث تلقائياً عن عامل تكامل mu(x) أو mu(y)
# إذا لم تكن المعادلة تامة، ثم نختبره على معادلات تمرين عوامل التكامل
import sympy as sp

x = sp.symbols('x')
y = sp.symbols('y', positive=True)       # نفترض y > 0 لتبسيط اللوغاريتمات

def integrating_factor(M, N):
    r = sp.simplify((sp.diff(M, y) - sp.diff(N, x)) / N)
    if not r.has(y):
        return sp.simplify(sp.exp(sp.integrate(r, x)))       # mu(x)
    r = sp.simplify((sp.diff(N, x) - sp.diff(M, y)) / M)
    if not r.has(x):
        return sp.simplify(sp.exp(sp.integrate(r, y)))       # mu(y)
    return None

def solve_exact(M, N, search=True):
    mu = sp.Integer(1)
    if sp.simplify(sp.diff(M, y) - sp.diff(N, x)) != 0:
        if not search:
            return None, None
        mu = integrating_factor(M, N)
        if mu is None:
            return None, None
        M, N = sp.simplify(mu * M), sp.simplify(mu * N)
    f = sp.integrate(M, x)
    g_prime = sp.simplify(N - sp.diff(f, y))
    return mu, sp.simplify(f + sp.integrate(g_prime, y))

tests = {
    "(a) xy dx + (2x^2 + 3y^2 - 20) dy": (x * y, 2 * x**2 + 3 * y**2 - 20),
    "(b) 6xy dx + (4y + 9x^2) dy":       (6 * x * y, 4 * y + 9 * x**2),
    "(c) y dx + (2x - y e^y) dy":        (y, 2 * x - y * sp.exp(y)),
    "(d) (x^2 + y^2 + x) dx + y dy":     (x**2 + y**2 + x, y),
}
for name, (M, N) in tests.items():
    mu, f = solve_exact(M, N)
    print(f"{name}\n    mu = {mu},   solution: {f} = C")
    # التحقق: df = mu (M dx + N dy)
    ok = sp.simplify(sp.diff(f, x) - mu * M) == 0 and sp.simplify(sp.diff(f, y) - mu * N) == 0
    print("    verified:", ok)
