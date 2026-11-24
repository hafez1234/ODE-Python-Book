# الفصل 12، التمرين 28: مخطط تفرع للبروسيلاتور (a = 1)
# سعة التذبذب max x - min x بدلالة b ، ومقارنتها بالنمو كجذر (b - 2)
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
a = 1.0
bs = np.linspace(1.5, 4.0, 51)
amp = []
for b in bs:
    f = lambda t, u: [a - (b + 1) * u[0] + u[0]**2 * u[1], b * u[0] - u[0]**2 * u[1]]
    # نبدأ قرب الاتزان ونترك وقتاً طويلاً لزوال المرحلة الانتقالية (بطيئة قرب العتبة)
    sol = solve_ivp(f, [0, 1500], [a + 0.1, b / a], rtol=1e-9, atol=1e-11, dense_output=True)
    x = sol.sol(np.linspace(1300, 1500, 20001))[0]
    amp.append(x.max() - x.min())
amp = np.array(amp)
for b, A in zip(bs[::5], amp[::5]):
    print(f"b = {b:.2f}: amplitude = {A:.4f}")
near = (bs > 2.0) & (bs < 2.3)
k = np.polyfit(np.sqrt(bs[near] - 2.0), amp[near], 1)
print(f"near threshold: amplitude ~ {k[0]:.3f} * sqrt(b - 2) + {k[1]:.3f}")
plt.figure(figsize=(6, 3.6))
plt.plot(bs, amp, "o", ms=3, label="simulation")
bb = np.linspace(2.0, 2.6, 100)
plt.plot(bb, k[0] * np.sqrt(bb - 2.0), "C3", label=r"fit $\propto\sqrt{b-2}$")
plt.axvline(2.0, color="0.6", ls=":")
plt.xlabel("$b$"); plt.ylabel(r"$\max x-\min x$"); plt.legend()
plt.tight_layout(); plt.savefig(os.path.join(HERE, "ex28.png"), dpi=120)
