# الحركية الإنزيمية: النظام الكامل  E + S <-> C -> E + P
# مقابل تقريب شبه الاستقرار (QSSA)
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

k1, km1, k2, e0, s0 = 10.0, 1.0, 1.0, 0.1, 1.0     # تراكيز بوحدة mM والزمن بالدقائق
Km, Vmax = (km1 + k2) / k1, k2 * e0
print(f"Km = {Km},  Vmax = {Vmax},  e0/(s0+Km) = {e0 / (s0 + Km):.3f}")
full = lambda t, u: [-k1 * (e0 - u[1]) * u[0] + km1 * u[1],
                     k1 * (e0 - u[1]) * u[0] - (km1 + k2) * u[1]]
qssa = lambda t, u: [-Vmax * u[0] / (Km + u[0])]
t = np.linspace(0, 40, 4001)
s, c = solve_ivp(full, [0, 40], [s0, 0], t_eval=t, method="LSODA", rtol=1e-10, atol=1e-12).y
sq = solve_ivp(qssa, [0, 40], [s0], t_eval=t, rtol=1e-10).y[0]
cq = e0 * sq / (Km + sq)                               # المركب في تقريب QSSA
print(f"max |s - s_qssa| = {np.max(np.abs(s - sq)):.4f} mM")
print(f"complex after the fast phase t=0.5: full {np.interp(0.5, t, c):.4f}, QSSA {np.interp(0.5, t, cq):.4f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.4))
a1.plot(t, s, label="substrate $s$ (full)"); a1.plot(t, sq, "--", label="$s$ (QSSA)")
a1.plot(t, 1 - s - c, color="C2", label="product $p$ (full)")
a1.set_xlabel("time (min)"); a1.set_ylabel("mM"); a1.legend(fontsize=9)
m = t <= 1
a2.plot(t[m], c[m], label="complex $c$ (full)"); a2.plot(t[m], cq[m], "--", label="$c$ (QSSA)")
a2.set_xlabel("time (min): the fast initial phase"); a2.set_ylabel("mM"); a2.legend(fontsize=9)
plt.tight_layout(); plt.show()
