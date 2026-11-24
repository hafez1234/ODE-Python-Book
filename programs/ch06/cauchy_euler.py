# معادلة كوشي-أويلر: a x^2 y'' + b x y' + c y = 0  والتجربة y = x^m
import sympy as sp

x = sp.symbols('x', positive=True)
m = sp.symbols('m')
y = sp.Function('y')

for a, b, c in [(1, -2, -4), (1, 3, 1), (1, -1, 5)]:
    indicial = sp.expand(a * m * (m - 1) + b * m + c)       # المعادلة الدليلية
    ode = a * x**2 * y(x).diff(x, 2) + b * x * y(x).diff(x) + c * y(x)
    print(f"m-equation: {indicial} = 0,  roots {sp.roots(indicial)}")
    print("   dsolve :", sp.dsolve(ode).rhs)

# غير متجانسة: x^2 y'' + x y' - y = x
print("nonhomogeneous:", sp.dsolve(x**2 * y(x).diff(x, 2) + x * y(x).diff(x) - y(x) - x).rhs)
