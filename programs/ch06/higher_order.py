# الحل العام لمعادلة متجانسة بمعاملات ثابتة من أي رتبة، مبنياً من الجذور وتكرارها
import sympy as sp

x, r = sp.symbols('x r')

def general_solution(coeffs):
    # coeffs = [a_n, ..., a_1, a_0] تبدأ بمعامل أعلى مشتقة
    P = sp.Poly(coeffs, r)                       # المعادلة المميزة
    terms, k = [], 1
    for root, m in sp.roots(P).items():          # m = عدد مرات تكرار الجذر
        a, b = sp.re(root), sp.im(root)
        if b < 0:
            continue                             # نأخذ من الزوج المترافق عضواً واحداً
        for j in range(m):
            if b == 0:
                terms.append(sp.Symbol(f"c{k}") * x**j * sp.exp(a * x)); k += 1
            else:
                terms.append(x**j * sp.exp(a * x) * (sp.Symbol(f"c{k}") * sp.cos(b * x)
                             + sp.Symbol(f"c{k+1}") * sp.sin(b * x))); k += 2
    return sp.factor(P.as_expr()), sum(terms)

for c in ([1, 2, -1, -2], [1, 0, -3, 2, 0], [1, 0, 8, 0, 16], [1, 0, 0, 8]):
    P, y = general_solution(c)
    print("P(r) =", P)
    print("   y =", y)
