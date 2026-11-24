# معادلة متجانسة: (x^2 + y^2) dx - 2xy dy = 0
import sympy as sp

x = sp.symbols('x')
y = sp.Function('y')
ode = sp.Eq(y(x).diff(x), (x**2 + y(x)**2) / (2 * x * y(x)))
print("hints:", sp.classify_ode(ode)[:3])
for s in sp.dsolve(ode, hint="1st_homogeneous_coeff_subs_dep_div_indep"):
    print(s)
# التحقق من الحل الضمني x^2 - y^2 = C x
C = sp.symbols('C')
Y = sp.sqrt(x**2 - C * x)
print("check:", sp.simplify(Y.diff(x) - (x**2 + Y**2) / (2 * x * Y)))
