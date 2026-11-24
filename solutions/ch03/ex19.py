# الفصل 3، التمرين 19: ملاءمة النموذج الأسي N0 e^{r t} للساعات الست الأولى
# من بيانات الخميرة (Carlson 1913) ومقارنة r بقيمتها في النموذج اللوجستي
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

HERE = os.path.dirname(os.path.abspath(__file__))
t = np.arange(19)
N = np.array([9.6, 18.3, 29.0, 47.2, 71.1, 119.1, 174.6, 257.3, 350.7,
              441.0, 513.3, 559.7, 594.8, 629.4, 640.8, 651.1, 655.9,
              659.6, 661.8])

expo = lambda t, N0, r: N0 * np.exp(r * t)
logistic = lambda t, K, r, N0: K / (1 + (K - N0) / N0 * np.exp(-r * t))

early = t <= 6                                    # الساعات 0..6
(N0e, re), _ = curve_fit(expo, t[early], N[early], p0=[10, 0.5])
(K, rl, N0l), _ = curve_fit(logistic, t, N, p0=[650, 0.5, 10])
print(f"exponential fit (t <= 6 h): N0 = {N0e:.2f}, r = {re:.4f} per hour")
print(f"logistic fit (all data):    K = {K:.1f}, r = {rl:.4f}, N0 = {N0l:.2f}")
print(f"ratio r_exp / r_logistic = {re / rl:.3f}")
# التفسير: حتى في البداية يكون المعدل الفعلي r (1 - N/K) أقل من r،
# فالملاءمة الأسية تعطي r أصغر من r اللوجستية
tt = np.linspace(0, 18, 300)
plt.plot(t, N, "o", label="data")
plt.plot(tt, logistic(tt, K, rl, N0l), label="logistic")
plt.plot(tt[tt <= 9], expo(tt[tt <= 9], N0e, re), "--", label="exponential (fit t<=6)")
plt.xlabel("t (h)"); plt.ylabel("yeast"); plt.legend()
plt.savefig(os.path.join(HERE, "ex19.png"), dpi=120)
