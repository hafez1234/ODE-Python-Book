# التمرين 6.27: تغيير الوسائط للرتبة الثالثة بقاعدة كرامر
# نختبر على y''' + y' = tan x  و  y''' - y' = e^{2x}
import sympy as sp

x = sp.symbols('x')

def var_params3(ys, f):
    # ys ثلاثة حلول مستقلة للمتجانسة ، و f الطرف الأيمن بعد القسمة على a_3
    M = sp.Matrix([[y.diff(x, k) for y in ys] for k in range(3)])
    W = sp.simplify(M.det())
    yp = 0
    for k in range(3):
        Mk = M.copy()
        Mk[:, k] = sp.Matrix([0, 0, 1])          # نستبدل العمود k
        uk = sp.integrate(sp.simplify(Mk.det() * f / W), x)
        yp += uk * ys[k]
    return W, sp.simplify(yp)

tests = [
    ("y''' + y' = tan x",    [sp.Integer(1), sp.cos(x), sp.sin(x)], sp.tan(x), lambda u: u.diff(x, 3) + u.diff(x)),
    ("y''' - y' = e^{2x}",   [sp.Integer(1), sp.exp(x), sp.exp(-x)], sp.exp(2 * x), lambda u: u.diff(x, 3) - u.diff(x)),
]
for name, ys, f, L in tests:
    W, yp = var_params3(ys, f)
    print(f"{name}:  W = {W},  y_p = {yp},  check = {sp.simplify(L(yp) - f)}")

# المقارنة بالمعاملات غير المعيّنة: y_p = A e^{2x}
A = sp.symbols('A')
print("undetermined coeffs:", sp.solve(sp.simplify((A * sp.exp(2 * x)).diff(x, 3)
                                               - (A * sp.exp(2 * x)).diff(x) - sp.exp(2 * x)), A))
