# طريقة تغيير الوسائط بدالة عامة واحدة
import sympy as sp

x = sp.symbols('x')

def var_params(y1, y2, f):
    # حل خاص للمعادلة y'' + p y' + q y = f إذا عُلم حلا المتجانسة y1, y2
    W = sp.simplify(y1 * y2.diff(x) - y1.diff(x) * y2)       # الرونسكيان
    u1 = sp.integrate(sp.simplify(-y2 * f / W), x)
    u2 = sp.integrate(sp.simplify(y1 * f / W), x)
    return W, sp.simplify(u1 * y1 + u2 * y2)

problems = [
    ("y'' + y = tan x",           sp.cos(x), sp.sin(x), sp.tan(x)),
    ("y'' - 3y' + 2y = sin(e^-x)", sp.exp(x), sp.exp(2 * x), sp.sin(sp.exp(-x))),
    ("y'' + 4y' + 4y = 3x e^-2x",  sp.exp(-2 * x), x * sp.exp(-2 * x), 3 * x * sp.exp(-2 * x)),
]
for name, y1, y2, f in problems:
    W, yp = var_params(y1, y2, f)
    print(f"{name:28s} W = {W},   y_p = {yp}")
