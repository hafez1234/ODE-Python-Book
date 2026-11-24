# البحث عن عامل تكامل يعتمد على x وحده أو على y وحده
import sympy as sp

x, y = sp.symbols('x y')

def integrating_factor(M, N):
    r = sp.simplify((sp.diff(M, y) - sp.diff(N, x)) / N)
    if not r.has(y):
        return sp.simplify(sp.exp(sp.integrate(r, x)))       # mu(x)
    r = sp.simplify((sp.diff(N, x) - sp.diff(M, y)) / M)
    if not r.has(x):
        return sp.simplify(sp.exp(sp.integrate(r, y)))       # mu(y)
    return None

for M, N in [(y**2 + y, -x), (2*y**2 + 3*x, 2*x*y), (x*y - 1, x**2 - x*y)]:
    mu = integrating_factor(M, N)
    print(f"M = {M},  N = {N}  ->  mu = {mu}")
    if mu is not None:
        test = sp.simplify(sp.diff(mu*M, y) - sp.diff(mu*N, x))
        print("   exact after multiplying?", test == 0)
