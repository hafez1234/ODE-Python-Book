# السقوط الحر، والمقاومة الخطية، والمقاومة التربيعية
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

m, g = 70.0, 9.81
k_lin, c_quad = 14.0, 0.25
vT_lin = m * g / k_lin
vT_quad = np.sqrt(m * g / c_quad)
print(f"terminal velocity: linear = {vT_lin:.1f} m/s, quadratic = {vT_quad:.1f} m/s")

t = np.linspace(0, 25, 500)
v_lin = vT_lin * (1 - np.exp(-k_lin * t / m))
v_quad = vT_quad * np.tanh(g * t / vT_quad)            # الحل الدقيق
num = solve_ivp(lambda t, v: g - c_quad / m * v**2, [0, 25], [0], t_eval=t, rtol=1e-8)
print("max |tanh formula - numeric| =", np.abs(num.y[0] - v_quad).max())
for name, v, vT in [("linear", v_lin, vT_lin), ("quadratic", v_quad, vT_quad)]:
    print(f"{name:9s}: 95% of v_T reached at t = {t[np.argmax(v >= 0.95*vT)]:.1f} s")

plt.plot(t, g * t, ":", color="0.5", label="no drag  $v=gt$")
plt.plot(t, v_lin, label="linear drag")
plt.plot(t, v_quad, label="quadratic drag")
plt.ylim(0, 70); plt.xlabel("$t$ (s)"); plt.ylabel("$v$ (m/s)"); plt.legend()
plt.show()
