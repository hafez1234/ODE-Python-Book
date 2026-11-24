# التمرين 6.26: أكبر قيمة لـ |y| على [0, 40] مقابل التردد w للمعادلة
# y'' + 4y = cos(w x) ، y(0) = y'(0) = 0
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

X = np.linspace(0, 40, 4000)
W = np.linspace(1, 3, 401)
peak = []
for w in W:
    s = solve_ivp(lambda t, z: [z[1], np.cos(w * t) - 4 * z[0]], [0, 40], [0, 0],
                  t_eval=X, rtol=1e-9, atol=1e-11)
    peak.append(np.abs(s.y[0]).max())
peak = np.array(peak)
i = peak.argmax()
print(f"peak at w = {W[i]:.3f},  max|y| = {peak[i]:.3f}  (resonance bound 40/4 = 10)")
# عند w = 2 تنمو السعة خطياً x/4 فأقصاها على الفترة 10 ، ولذلك القمة منتهية
plt.plot(W, peak)
plt.axvline(2, color="gray", ls=":")
plt.xlabel(r"$\omega$"); plt.ylabel(r"$\max_{[0,40]}|y|$")
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ex26_peak.png"), dpi=120)
