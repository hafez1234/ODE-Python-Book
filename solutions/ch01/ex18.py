# التمرين 1.18: التحقق بمكتبة SymPy من إجابات تمرين حذف الثوابت
# نعوّض كل عائلة في المعادلة التفاضلية المقترحة ونتأكد أن الفرق يساوي صفراً
import sympy as sp

x, C, A, B, a, k = sp.symbols('x C A B a k')

checks = {
    "(a) y = C e^(3x),  y' = 3y":
        (C * sp.exp(3 * x), lambda y: y.diff(x) - 3 * y),
    "(b) y = Ax + B,    y'' = 0":
        (A * x + B, lambda y: y.diff(x, 2)),
    "(c) y = A cos3x + B sin3x,  y'' + 9y = 0":
        (A * sp.cos(3 * x) + B * sp.sin(3 * x), lambda y: y.diff(x, 2) + 9 * y),
    "(d) y^2 = 4ax,     y = 2x y'":
        (2 * sp.sqrt(a * x), lambda y: y - 2 * x * y.diff(x)),
}
for name, (y, residual) in checks.items():
    print(f"{name:45s} residual = {sp.simplify(residual(y))}")

# (هـ) الدوائر المارة بالأصل ومراكزها على محور y : x^2 + y^2 = 2 k y (معادلة ضمنية)
X, Y = sp.symbols('X Y')
F = X**2 + Y**2 - 2 * k * Y
dydx = -sp.diff(F, X) / sp.diff(F, Y)
k_val = sp.solve(F, k)[0]                    # نحذف الثابت k
res = sp.simplify(dydx.subs(k, k_val) - 2 * X * Y / (X**2 - Y**2))
print(f"{'(e) circles, y = 2xy/(x^2 - y^2)':45s} residual = {res}")
