# تكوين المعادلة التفاضلية بحذف الثوابت من y = C1 e^x + C2 e^(-2x)
import sympy as sp

x, C1, C2 = sp.symbols('x C1 C2')
Y, Yp, Ypp = sp.symbols('y yp ypp')            # y و y' و y'' كرموز عادية

y = C1 * sp.exp(x) + C2 * sp.exp(-2 * x)
eqs = [sp.Eq(Y, y), sp.Eq(Yp, sp.diff(y, x))]  # معادلتان لإيجاد الثابتين
sol = sp.solve(eqs, [C1, C2])
ode = sp.simplify(Ypp - sp.diff(y, x, 2).subs(sol))
print("C1, C2 =", sol)
print("ODE    :", sp.expand(ode), "= 0")
