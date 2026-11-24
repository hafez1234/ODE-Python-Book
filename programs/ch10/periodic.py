# تحويل موجة مربعة دورية: 1 على [0,1) و 0 على [1,2)
import numpy as np
import sympy as sp
from scipy.integrate import quad

t, s = sp.symbols('t s', positive=True)
F = sp.integrate(sp.exp(-s * t), (t, 0, 1)) / (1 - sp.exp(-2 * s))       # صيغة الدالة الدورية
print("F(s) =", sp.simplify(F), "   equals 1/(s(1+e^-s)):",
      sp.simplify(F - 1 / (s * (1 + sp.exp(-s)))) == 0)

# تحقق عددي من التعريف مباشرة: نجمع التكامل على 60 دوراً
for sv in [0.5, 1.0, 3.0]:
    num = sum(quad(lambda x: np.exp(-sv * x), 2 * k, 2 * k + 1)[0] for k in range(60))
    print(f"s = {sv}:  integral = {num:.10f},  formula = {1 / (sv * (1 + np.exp(-sv))):.10f}")
