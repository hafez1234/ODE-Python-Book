# جبر المؤثرات: نطبق كثيرة حدود في D على دالة
import sympy as sp

x, a, D = sp.symbols('x a D')
y = sp.Function('y')

def apply(f, u):
    """f(D)[u]  where f is a polynomial in D"""
    P = sp.Poly(sp.expand(f), D)
    return sp.expand(sum(c * u.diff(x, k) for (k,), c in P.terms()))

# (D-1)(D-2) و D^2 - 3D + 2 يعطيان النتيجة نفسها
print("(D-1)(D-2)[x^3]   =", apply((D - 1) * (D - 2), x**3))
print("(D^2-3D+2)[x^3]   =", apply(D**2 - 3 * D + 2, x**3))

# f(D) e^{ax} = f(a) e^{ax}
f = D**3 - 6 * D**2 + 11 * D - 6
print("f(D)[e^{ax}] / e^{ax} =", sp.factor(sp.simplify(apply(f, sp.exp(a * x)) / sp.exp(a * x))))

# مبرهنة الإزاحة: f(D)[e^{ax} V] = e^{ax} f(D+a)[V]
V = sp.sin(x)
lhs = apply(f, sp.exp(a * x) * V)
rhs = sp.exp(a * x) * apply(f.subs(D, D + a), V)
print("shift theorem holds:", sp.simplify(lhs - rhs) == 0)

# مع معاملات متغيرة لا يتبادل الضرب: (D+x)(D-x) != (D-x)(D+x)
op = lambda c: (lambda u: u.diff(x) + c * u)          # D + c(x)
A = op(x)(op(-x)(y(x)))
B = op(-x)(op(x)(y(x)))
print("(D+x)(D-x)y - (D-x)(D+x)y =", sp.simplify(A - B))
