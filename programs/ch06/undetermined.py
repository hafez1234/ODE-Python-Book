# طريقة المعاملات غير المعيّنة: نعوض الصورة المقترحة ونساوي المعاملات
import sympy as sp

x = sp.symbols('x')
A, B, C, D = sp.symbols('A B C D')

def find_coeffs(L, g, yp, unknowns):
    residual = sp.expand(L(yp) - g)              # يجب أن يساوي صفراً لكل x
    sol = sp.solve_undetermined_coeffs(residual, unknowns, x)
    return sol, (yp.subs(sol) if sol else None)

# المثال: y'' + 4y' + 4y = 4x^2 + 6e^x
L1 = lambda u: u.diff(x, 2) + 4 * u.diff(x) + 4 * u
print(find_coeffs(L1, 4 * x**2 + 6 * sp.exp(x), A * x**2 + B * x + C + D * sp.exp(x), [A, B, C, D]))

# مثال قاعدة التعديل: y'' - 3y' + 2y = 2x^2 + 3e^{2x}
# الدالة e^{2x} حل للمتجانسة، فنضرب حدها وحده في x
L2 = lambda u: u.diff(x, 2) - 3 * u.diff(x) + 2 * u
print(find_coeffs(L2, 2 * x**2 + 3 * sp.exp(2 * x), A * x**2 + B * x + C + D * x * sp.exp(2 * x), [A, B, C, D]))

# ماذا لو نسينا الضرب في x ؟
print(find_coeffs(L2, 3 * sp.exp(2 * x), D * sp.exp(2 * x), [D]))
