# التمرين 0.10: اشتقاق وتكامل وحل معادلة جبرية بمكتبة SymPy
import sympy as sp

x = sp.symbols('x')
print("d/dx (x^3 ln x)   =", sp.diff(x**3 * sp.log(x), x))
print("int x e^(2x) dx   =", sp.integrate(x * sp.exp(2 * x), x))
print("roots of cubic    =", sp.solve(x**3 - 6 * x**2 + 11 * x - 6, x))
