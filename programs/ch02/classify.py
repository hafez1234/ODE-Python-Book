# دع SymPy يقترح طريقة الحل المناسبة لكل معادلة
import sympy as sp

x = sp.symbols('x')
y = sp.Function('y')
Y, dY = y(x), y(x).diff(x)
equations = {
    "y' = x*y**2":             sp.Eq(dY, x * Y**2),
    "y' = (x**2+y**2)/(2xy)":  sp.Eq(dY, (x**2 + Y**2) / (2 * x * Y)),
    "(2xy+3) + (x**2-1)y' = 0": sp.Eq(2*x*Y + 3 + (x**2 - 1) * dY, 0),
    "y' + y = x":              sp.Eq(dY + Y, x),
    "x y' + y = x**2 y**2":    sp.Eq(x * dY + Y, x**2 * Y**2),
}
for name, eq in equations.items():
    hints = [h for h in sp.classify_ode(eq) if not h.endswith("_Integral")]
    print(f"{name:27s} -> {hints[:3]}")
