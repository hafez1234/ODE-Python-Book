# الرونسكيان: اختبار الاستقلال الخطي وصيغة آبل
import sympy as sp

x = sp.symbols('x', positive=True)
sets = {
    "e^x, e^-x":            [sp.exp(x), sp.exp(-x)],
    "cos 3x, sin 3x":       [sp.cos(3 * x), sp.sin(3 * x)],
    "e^x, e^2x, e^3x":      [sp.exp(x), sp.exp(2 * x), sp.exp(3 * x)],
    "x^2, x^2 ln x":        [x**2, x**2 * sp.log(x)],
    "1+x, 2-x, 3x":         [1 + x, 2 - x, 3 * x],
}
for name, fs in sets.items():
    W = sp.simplify(sp.wronskian(fs, x))
    print(f"W({name:16s}) = {W}")

# صيغة آبل للمعادلة x^2 y'' - 3x y' + 4y = 0 : p = -3/x
p = -3 / x
print("Abel: W = C *", sp.simplify(sp.exp(-sp.integrate(p, x))))
