# مبدأ التراكب: المعادلة الخطية x^2 y'' - 3x y' + 4y = 0 مقابل معادلة غير خطية
import sympy as sp

x = sp.symbols('x', positive=True)
C1, C2 = sp.symbols('C1 C2')
L = lambda y: x**2 * sp.diff(y, x, 2) - 3 * x * sp.diff(y, x) + 4 * y   # المؤثر الخطي

y1, y2 = x**2, x**2 * sp.log(x)
print("L[y1]           =", sp.simplify(L(y1)))
print("L[y2]           =", sp.simplify(L(y2)))
print("L[C1 y1 + C2 y2] =", sp.simplify(L(C1 * y1 + C2 * y2)))

# معادلة غير خطية y' = y^2 : الحل y = -1/x، لكن 2y ليس حلاً
N = lambda y: sp.diff(y, x) - y**2
print("nonlinear, y = -1/x :", sp.simplify(N(-1 / x)))
print("nonlinear, y = -2/x :", sp.simplify(N(-2 / x)))
