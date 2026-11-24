# حل y'' - 3y' + 2y = e^{3t} ، y(0)=1 ، y'(0)=0 بتحويل لابلاس خطوة بخطوة
import sympy as sp

t, s = sp.symbols('t s', positive=True)
Y = sp.symbols('Y')
y0, y1 = 1, 0
# الخطوة 1: نحول المعادلة (تحويل المشتقات مع الشروط الابتدائية)
eq = sp.Eq((s**2 * Y - s * y0 - y1) - 3 * (s * Y - y0) + 2 * Y, 1 / (s - 3))
# الخطوة 2: نحل المعادلة الجبرية لـ Y
Ys = sp.solve(eq, Y)[0]
print("Y(s) =", sp.factor(Ys))
# الخطوة 3: كسور جزئية ثم التحويل العكسي
print("partial fractions:", sp.apart(Ys, s))
y = sp.inverse_laplace_transform(sp.apart(Ys, s), s, t)
print("y(t) =", sp.expand(sp.simplify(y)))
# التحقق بـ dsolve
u = sp.Function('u')
sol = sp.dsolve(u(t).diff(t, 2) - 3 * u(t).diff(t) + 2 * u(t) - sp.exp(3 * t),
                ics={u(0): 1, u(t).diff(t).subs(t, 0): 0})
print("dsolve:", sp.expand(sol.rhs))
