# التحقق من أن دالة ما حلٌّ لمعادلة تفاضلية: y'' - y' - 2y = 0
import sympy as sp

x, C1, C2 = sp.symbols('x C1 C2')
y = C1 * sp.exp(2 * x) + C2 * sp.exp(-x)          # الحل المقترح

lhs = sp.diff(y, x, 2) - sp.diff(y, x) - 2 * y     # نعوّض في الطرف الأيسر
print("y'' - y' - 2y =", sp.simplify(lhs))

# التحقق من حل ضمني: x^2 + y^2 = 25 للمعادلة y' = -x/y
Y = sp.Function('Y')(x)
implicit = x**2 + Y**2 - 25
dYdx = sp.solve(sp.diff(implicit, x), sp.diff(Y, x))[0]   # اشتقاق ضمني
print("dy/dx from implicit relation:", dYdx)
