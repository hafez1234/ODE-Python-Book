# التمرين 2.25: حل y' = y/x + x/y بطريقتين مما تقترحه classify_ode ومقارنة الناتج
import sympy as sp

x = sp.symbols('x', positive=True)
y = sp.Function('y')
ode = sp.Eq(y(x).diff(x), y(x) / x + x / y(x))
hints = [h for h in sp.classify_ode(ode) if not h.endswith("_Integral")]
print("suggested hints:", hints)
for h in ["Bernoulli", "1st_homogeneous_coeff_subs_dep_div_indep"]:
    if h in hints:
        sol = sp.dsolve(ode, hint=h)
        print(f"\n{h}:\n   {sol}")
        print("   check:", [sp.checkodesol(ode, s)[0] for s in (sol if isinstance(sol, list) else [sol])])
# كلا الشكلين يكافئ y^2 = 2 x^2 (ln x + C) بعد التربيع
