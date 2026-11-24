# مؤثر أويلر theta = x D ، وتطبيقه على قرص دوّار (إجهادات الطرد المركزي)
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

r, K, C1, C2 = sp.symbols('r K C1 C2', positive=True)
u = C1 * r + C2 / r - K * r**3 / 8                  # الحل العام الذي نجده في المثال
ode = r**2 * u.diff(r, 2) + r * u.diff(r) - u + K * r**3
print("check ODE:", sp.simplify(ode))

# قرص فولاذي مصمت نصف قطره b يدور بسرعة 3000 دورة في الدقيقة
# الكثافة بالكغ لكل متر مكعب، ونسبة بواسون، ونصف القطر بالمتر
rho, nu, b = 7800.0, 0.3, 0.3
w = 3000 * 2 * np.pi / 60
R = np.linspace(0, b, 200)
sig_r = rho * w**2 / 8 * (3 + nu) * (b**2 - R**2)
sig_t = rho * w**2 / 8 * ((3 + nu) * b**2 - (1 + 3 * nu) * R**2)
print(f"omega = {w:.1f} rad/s,  max stress (centre) = {sig_r[0] / 1e6:.2f} MPa")
print(f"hoop stress at rim = {sig_t[-1] / 1e6:.2f} MPa")

plt.plot(100 * R, sig_r / 1e6, label=r"radial $\sigma_r$")
plt.plot(100 * R, sig_t / 1e6, "--", label=r"hoop $\sigma_\theta$")
plt.xlabel("$r$ (cm)"); plt.ylabel("stress (MPa)"); plt.ylim(0, None); plt.legend()
plt.show()
