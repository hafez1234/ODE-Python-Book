# نظام الخزانين بتحويل لابلاس: نظام جبري في X و Y ثم تحويل عكسي
import sympy as sp

t, s = sp.symbols('t s', positive=True)
X, Y = sp.symbols('X Y')
r = sp.Rational
# x' = 1.2 - 0.08 x + 0.02 y,  y' = 0.08 x - 0.08 y,  x(0) = y(0) = 0
eqs = [sp.Eq(s * X, r(6, 5) / s - r(8, 100) * X + r(2, 100) * Y),
       sp.Eq(s * Y, r(8, 100) * X - r(8, 100) * Y)]
sol = sp.solve(eqs, [X, Y])
for name, F in [("X", sol[X]), ("Y", sol[Y])]:
    print(f"{name}(s) partial fractions:", sp.apart(sp.factor(F), s))
    f = sp.inverse_laplace_transform(sp.apart(F, s), s, t)
    print(f"   inverse: {sp.expand(f)}")
    # مبرهنتا القيمة الابتدائية والنهائية (الأقطاب سالبة)
    poles = list(sp.roots(sp.denom(sp.factor(s * F)), s))
    print(f"   poles of sF: {poles}")
    print(f"   lim s->0 sF = {sp.limit(s * F, s, 0)},  lim s->oo sF = {sp.limit(s * F, s, sp.oo)}")
