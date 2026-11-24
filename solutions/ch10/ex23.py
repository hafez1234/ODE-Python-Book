# التمرين 10.23: مبرهنة القيمة النهائية مع التحقق من شرط الأقطاب
import sympy as sp

s = sp.symbols('s')
t = sp.symbols('t', positive=True)

def final_value(F):
    G = sp.factor(sp.cancel(s * F))
    poles = sp.roots(sp.denom(G), s)
    bad = [p for p in poles if sp.re(p) >= 0]
    if bad:
        print(f"  WARNING: poles of sF with Re >= 0: {bad}  -> theorem does not apply")
        return None
    return sp.limit(G, s, 0)

for F in [1 / (s * (s + 1) * (s + 2)), 1 / (s * (s**2 + 1)), 1 / (s * (s - 1))]:
    print("F =", F)
    fv = final_value(F)
    sp_s = sp.symbols('p', positive=True)
    exact = sp.inverse_laplace_transform(F.subs(s, sp_s), sp_s, t)
    print("  final value from theorem:", fv, "   exact f(t) =", sp.simplify(exact),
          "   limit t->oo:", sp.limit(exact, t, sp.oo))
