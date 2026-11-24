# الرياضيات الرمزية بمكتبة SymPy
import sympy as sp

x = sp.symbols('x')
f = x**2 * sp.exp(-x)

print("f'(x)       =", sp.diff(f, x))
print("f''(x)      =", sp.simplify(sp.diff(f, x, 2)))
print("int f dx    =", sp.integrate(f, x))
print("int_0^oo f  =", sp.integrate(f, (x, 0, sp.oo)))
print("roots of f' =", sp.solve(sp.diff(f, x), x))
print("Taylor e^x  =", sp.series(sp.exp(x), x, 0, 5))
