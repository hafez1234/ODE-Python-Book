# المؤثر العكسي بالكسور الجزئية: 1/(D-a) g = e^{ax} * integral(e^{-ax} g)
import sympy as sp

x, D = sp.symbols('x D')

def inv_linear(a, g):
    return sp.simplify(sp.exp(a * x) * sp.integrate(sp.exp(-a * x) * g, x))

def inv_op(f, g):
    """particular solution of f(D) y = g using partial fractions of 1/f(D)"""
    yp = 0
    for term in sp.Add.make_args(sp.apart(1 / f, D)):   # c / (D-a)^k
        num, den = term.as_numer_denom()
        P = sp.Poly(den, D)                  # المقام كثيرة حدود في D
        (a, k), = sp.roots(P).items()        # جذر واحد a مكرر k مرة
        c = num / P.LC()                     # المعامل الثابت كله
        u = c * g
        for _ in range(k):                   # نكرر 1/(D-a) عدد k مرات
            u = inv_linear(a, u)
        yp += u
    return sp.simplify(yp)

def residual(f, yp, g):                      # f(D)[yp] - g يجب أن يساوي 0
    P = sp.Poly(f, D)
    return sp.simplify(sum(c * yp.diff(x, j) for (j,), c in P.terms()) - g)

f = D**2 - 3 * D + 2
print("1/f(D) =", sp.apart(1 / f, D))
for g in [sp.exp(3 * x) / (1 + sp.exp(x)), sp.sin(sp.exp(-x)), x * sp.exp(2 * x)]:
    yp = inv_op(f, g)
    print(f"g = {str(g):20s} y_p = {yp}    check: {residual(f, yp, g)}")

# جذر مكرر ومعاملات مثل 1/(2(D-1)^2)
f2 = (D - 1)**2 * (D + 1)
print("1/f(D) =", sp.apart(1 / f2, D))
for g in [sp.exp(x), x]:
    yp = inv_op(f2, g)
    print(f"g = {str(g):20s} y_p = {yp}    check: {residual(f2, yp, g)}")
