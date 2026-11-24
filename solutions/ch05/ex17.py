# الفصل 5، التمرين 17: دالة reduce_order(y1, p) وتطبيقها على فقرات تمرين تخفيض الرتبة
import sympy as sp

x = sp.symbols('x', positive=True)
y = sp.Function('y')

def reduce_order(y1, p):
    w = sp.exp(-sp.integrate(p, x))
    u = sp.integrate(sp.simplify(w / y1**2), x)
    return sp.simplify(y1 * u)

# (a2, a1, a0, y1): المعادلة a2 y'' + a1 y' + a0 y = 0
problems = {
    "(a)": (1, -6, 9, sp.exp(3 * x)),
    "(b)": (x**2, -7 * x, 16, x**4),
    "(c)": (x**2, x, 1, sp.cos(sp.log(x))),
    "(d)": (1 - 2 * x - x**2, 2 * (1 + x), -2, x + 1),
}
for name, (a2, a1, a0, y1) in problems.items():
    y2 = sp.trigsimp(sp.expand_trig(reduce_order(y1, sp.simplify(a1 / a2))))
    ode = sp.Eq(a2 * y(x).diff(x, 2) + a1 * y(x).diff(x) + a0 * y(x), 0)
    ok = sp.checkodesol(ode, sp.Eq(y(x), y2))
    print(f"{name} y1 = {y1}:  y2 = {y2}   checkodesol -> {ok}")
# ملاحظة: في (ج) و(د) ينعدم y1 عند بعض النقاط؛ الصيغة تصح على كل فترة جزئية
# والناتج (sin(ln x) و x^2 + 1 بعد حذف مضاعف y1) يمتد حلاً على الفترة كلها
