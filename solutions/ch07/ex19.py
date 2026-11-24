# التمرين 7.19: الدالة inv_op مع جذور مركبة باستخدام apart(..., full=True).doit()
# نختبرها على (D^2+1) y = sec x ونتحقق بالتعويض
import sympy as sp

x, D = sp.symbols('x D')

def inv_linear(a, g):
    return sp.exp(a * x) * sp.integrate(sp.exp(-a * x) * g, x)

def inv_op(f, g):
    yp = 0
    pf = sp.apart(1 / f, D, full=True).doit()        # كسور صريحة حتى للجذور المركبة
    for term in sp.Add.make_args(pf):
        num, den = term.as_numer_denom()
        P = sp.Poly(den, D)
        (a, k), = sp.roots(P).items()
        u = num / P.LC() * g
        for _ in range(k):
            u = inv_linear(a, u)
        yp += u
    return yp

f = D**2 + 1
print("1/f(D) =", sp.apart(1 / f, D, full=True).doit())
yp = inv_op(f, 1 / sp.cos(x))
print("raw y_p =", sp.simplify(yp))
check = sp.simplify(yp.diff(x, 2) + yp - 1 / sp.cos(x))
print("check (complex form):", sp.simplify(sp.expand(check.rewrite(sp.exp))))
# الصيغة الحقيقية المتوقعة من التمرين 6.12 (أ)
ref = x * sp.sin(x) + sp.cos(x) * sp.log(sp.cos(x))
print("expected:", ref, "  check:", sp.simplify(ref.diff(x, 2) + ref - 1 / sp.cos(x)))
# الفرق بين الحلين حل للمتجانسة: نتحقق عددياً عند عدة نقاط
d = sp.lambdify(x, sp.simplify(yp - ref), "mpmath")
dd = sp.lambdify(x, sp.simplify((yp - ref).diff(x, 2) + (yp - ref)), "mpmath")
for t in [0.1, 0.5, 1.0]:
    print(f"x = {t}:  (y_p - expected)'' + (y_p - expected) = {complex(dd(t)):.2e}")
