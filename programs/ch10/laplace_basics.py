# تحويل لابلاس في SymPy: جدول صغير وخواص أساسية
import sympy as sp

t, s = sp.symbols('t s', positive=True)
a, b = sp.symbols('a b', positive=True)
L = lambda f: sp.simplify(sp.laplace_transform(f, t, s, noconds=True))

for f in [sp.Integer(1), t, t**3, sp.exp(a * t), sp.sin(b * t), sp.cos(b * t), t * sp.sin(b * t)]:
    print(f"L{{{str(f):10s}}} = {L(f)}")

f = sp.Function('f')
print("L{f'} =", sp.laplace_transform(f(t).diff(t), t, s, noconds=True))
print("shift: L{e^{2t} cos 3t} =", L(sp.exp(2 * t) * sp.cos(3 * t)))
print("t*f  : L{t e^{-t}}      =", L(t * sp.exp(-t)))
