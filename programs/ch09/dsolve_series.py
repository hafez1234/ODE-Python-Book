# SymPy يحل بالمتسلسلات: نقطة عادية ونقطة شاذة منتظمة
import sympy as sp

x = sp.symbols('x')
y = sp.Function('y')
print(sp.dsolve(y(x).diff(x, 2) - x * y(x), hint="2nd_power_series_ordinary", n=8))
print(sp.dsolve((1 + x**2) * y(x).diff(x, 2) + x * y(x).diff(x) - y(x),
                hint="2nd_power_series_ordinary", n=9))
print(sp.dsolve(2 * x * y(x).diff(x, 2) + y(x).diff(x) + y(x), hint="2nd_power_series_regular", n=4))
