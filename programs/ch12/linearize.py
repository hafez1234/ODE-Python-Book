# التقريب الخطي بمكتبة SymPy: البندول المخمد  theta' = w ,  w' = -sin(theta) - 0.5 w
import sympy as sp

th, w = sp.symbols("theta omega", real=True)
F = sp.Matrix([w, -sp.sin(th) - sp.Rational(1, 2) * w])   # الحقل المتجهي
J = F.jacobian([th, w])                                     # المصفوفة اليعقوبية
print("J =", J)

def classify(A):                           # التصنيف من الأثر والمحدد (الفصل 11)
    tr, det = A.trace(), A.det()
    disc = tr**2 - 4 * det
    if det < 0: return "saddle"
    if tr == 0: return "center (linear) - inconclusive"
    kind = "spiral" if disc < 0 else "node"
    return ("stable " if tr < 0 else "unstable ") + kind

for eq in [(0, 0), (sp.pi, 0)]:
    A = J.subs({th: eq[0], w: eq[1]})
    lam = [sp.N(v, 4) for v in A.eigenvals()]
    print(f"at {eq}: A = {A.tolist()}, eig = {lam} -> {classify(A)}")
