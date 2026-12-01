# معادلات من الرتبة الثانية قابلة للتخفيض: تحقق رمزي من مثالين، ثم سرعة الإفلات عددياً
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
from scipy.integrate import solve_ivp

# (1) تحقق رمزي: نعوض الحلين اللذين وجدناهما يدوياً في معادلتيهما
x, C1, C2 = sp.symbols('x C1 C2')
yA = x**3 + C1 * x**2 / 2 + C2                    # حل x y'' - y' = 3x^2
print("x y'' - y' - 3x^2 =", sp.simplify(x * yA.diff(x, 2) - yA.diff(x) - 3 * x**2))
yB = 1 / (1 - x)                                  # حل y'' = 2 y y' مع y(0) = y'(0) = 1
print("y'' - 2 y y'      =", sp.simplify(yB.diff(x, 2) - 2 * yB * yB.diff(x)))

# (2) سرعة الإفلات: r'' = -g R^2 / r^2 ، r(0) = R ، r'(0) = v0
g, R = 9.81, 6.371e6                              # m/s^2 ، m
v_esc = np.sqrt(2 * g * R)
print(f"escape velocity = {v_esc / 1000:.2f} km/s")

def rhs(t, z):                                    # z = [r, v]
    return [z[1], -g * R**2 / z[0]**2]

T = 20 * 3600                                     # عشرون ساعة
tt = np.linspace(0, T, 2000)
for v0 in [10e3, v_esc, 12e3]:
    s = solve_ivp(rhs, [0, T], [R, v0], t_eval=tt, rtol=1e-9, atol=1.0)
    plt.plot(s.t / 3600, s.y[0] / R, label=f"$v_0$ = {v0 / 1000:.2f} km/s")
    if v0 < v_esc:                                # أقصى ارتفاع: عددياً ومن تكامل الطاقة
        r_max = g * R**2 / (g * R - v0**2 / 2)
        print(f"v0 = 10 km/s: max r/R = {s.y[0].max() / R:.3f}"
              f" (formula {r_max / R:.3f})")
plt.xlabel("$t$ (hours)"); plt.ylabel("$r / R$"); plt.legend()
plt.show()
