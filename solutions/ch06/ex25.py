# التمرين 6.25: الحل العام للمعادلة y^(6) - y = 0 بالدالة general_solution
# الجذور هي الجذور السادسة للواحد exp(i k pi/3)
import sympy as sp

x, r = sp.symbols('x r')

def general_solution(coeffs):
    # coeffs = [a_n, ..., a_1, a_0] تبدأ بمعامل أعلى مشتقة
    P = sp.Poly(coeffs, r)
    terms, k = [], 1
    for root, m in sp.roots(P).items():
        a, b = sp.re(root), sp.im(root)
        if b < 0:
            continue
        for j in range(m):
            if b == 0:
                terms.append(sp.Symbol(f"c{k}") * x**j * sp.exp(a * x)); k += 1
            else:
                terms.append(x**j * sp.exp(a * x) * (sp.Symbol(f"c{k}") * sp.cos(b * x)
                             + sp.Symbol(f"c{k+1}") * sp.sin(b * x))); k += 2
    return sp.factor(P.as_expr()), sum(terms)

P, y = general_solution([1, 0, 0, 0, 0, 0, -1])
print("P(r) =", P)
print("y =", y)
roots = sp.roots(sp.Poly(r**6 - 1, r))
print("roots:", [sp.nsimplify(z) for z in roots])
# كل جذر z يحقق z^6 = 1 ، وهي e^{i k pi/3} للقيم k = 0..5
print("all |z| = 1:", all(sp.simplify(sp.Abs(z) - 1) == 0 for z in roots))
print("check ODE:", sp.simplify(y.diff(x, 6) - y))
