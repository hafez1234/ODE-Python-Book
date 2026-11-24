# تفاعلات متتالية A -> B -> C : تركيز المادة الوسيطة B
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

A0 = 1.0
def B_exact(t, k1, k2):
    if np.isclose(k1, k2):
        return k1 * A0 * t * np.exp(-k1 * t)                       # حالة الجذر المكرر
    return k1 * A0 / (k2 - k1) * (np.exp(-k1 * t) - np.exp(-k2 * t))

t = np.linspace(0, 8, 400)
for k1, k2 in [(1.0, 0.5), (1.0, 1.0), (1.0, 2.0)]:
    rhs = lambda t, z: [-k1 * z[0], k1 * z[0] - k2 * z[1], k2 * z[1]]
    s = solve_ivp(rhs, [0, 8], [A0, 0, 0], t_eval=t, rtol=1e-10, atol=1e-12)
    err = np.abs(s.y[1] - B_exact(t, k1, k2)).max()
    tmax = 1 / k1 if k1 == k2 else np.log(k1 / k2) / (k1 - k2)
    print(f"k1 = {k1}, k2 = {k2}:  t_max = {tmax:.3f},  B_max = {B_exact(tmax, k1, k2):.4f},"
          f"  max error = {err:.1e}")
    plt.plot(t, s.y[1], label=f"$k_1={k1},\\ k_2={k2}$")
plt.xlabel("$t$"); plt.ylabel("$[B]$"); plt.legend()
plt.show()
