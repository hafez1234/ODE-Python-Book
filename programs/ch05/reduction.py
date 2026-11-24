# تخفيض الرتبة: إذا عرفنا حلاً y1 للمعادلة y'' + p y' + q y = 0 فإن
# y2 = y1 * integral( exp(-integral p) / y1^2 )
import sympy as sp

x = sp.symbols('x')

def second_solution(y1, p):
    w = sp.exp(-sp.integrate(p, x))                  # عامل آبل
    u = sp.integrate(sp.simplify(w / y1**2), x)
    return sp.simplify(y1 * u)

problems = [
    ("x^2 y'' - 3x y' + 4y = 0", x**2, -3 / x),
    ("y'' - 4y' + 4y = 0", sp.exp(2 * x), sp.Integer(-4)),
    ("(1-x^2) y'' - 2x y' + 2y = 0", x, -2 * x / (1 - x**2)),
]
for name, y1, p in problems:
    print(f"{name:32s} y1 = {str(y1):8s} ->  y2 = {second_solution(y1, p)}")
