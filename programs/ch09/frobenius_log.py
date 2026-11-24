# الحالة الثالثة لفروبينيوس: الحل الثاني لمعادلة بيسل من الرتبة 1
import numpy as np
import sympy as sp
from scipy.special import jv, yv

x = sp.symbols('x', positive=True)
L = lambda y: sp.expand(x**2 * y.diff(x, 2) + x * y.diff(x) + (x**2 - 1) * y)
print("L[1/x] =", L(1 / x), "   L[x] =", L(x))    # الباقي x لا يُلغى

K = 8                                               # عدد الحدود
J1 = sum((-1)**m * (x / 2)**(2*m + 1) / (sp.factorial(m) * sp.factorial(m + 1))
         for m in range(K))
C = sp.Symbol('C')
b = sp.symbols(f'b0:{2*K}')
v = sum(b[n] * x**(n - 1) for n in range(2 * K))
R = L(C * J1 * sp.log(x) + v).subs(sp.log(x), 0)   # حدود اللوغاريتم تختفي
eqs = [R.coeff(x, k) for k in range(-1, 2 * K - 2)]
sol = sp.solve(eqs + [b[0] - 1, b[2]], [C, *b[:2 * K - 1]], dict=True)[0]
y2 = (C * J1 * sp.log(x) + v).subs(sol).subs({bb: 0 for bb in b})
print("C =", sol[C])
print("y2 =", sp.series(y2, x, 0, 6))

# تحقق عددي: النسبة التالية ثابتة، فـ Y1 تركيب خطي من y2 و J1
f = sp.lambdify(x, y2, "numpy")
for xx in [0.2, 0.5, 1.0, 1.5]:
    ratio = (f(xx) + np.pi / 2 * yv(1, xx)) / jv(1, xx)
    print(f"x = {xx}:  (y2 + pi/2 Y1)/J1 = {ratio:.10f}")
