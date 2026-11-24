# ملاءمة النموذج اللوجستي لبيانات نمو الخميرة (Carlson 1913)
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

t = np.arange(19)                                         # الزمن بالساعات
N = np.array([9.6, 18.3, 29.0, 47.2, 71.1, 119.1, 174.6, 257.3, 350.7,
              441.0, 513.3, 559.7, 594.8, 629.4, 640.8, 651.1, 655.9,
              659.6, 661.8])                               # كمية الخميرة

def logistic(t, K, r, N0):
    return K / (1 + (K - N0) / N0 * np.exp(-r * t))

(K, r, N0), cov = curve_fit(logistic, t, N, p0=[650, 0.5, 10])
print(f"K  = {K:.1f}\nr  = {r:.4f} per hour\nN0 = {N0:.2f}")
t_star = np.log((K - N0) / N0) / r                        # نقطة الانعطاف
print(f"inflection at t = {t_star:.2f} h, N = K/2 = {K/2:.1f}")
rms = np.sqrt(np.mean((N - logistic(t, K, r, N0))**2))
print(f"RMS error = {rms:.2f}")

tt = np.linspace(0, 18, 300)
plt.plot(t, N, "o", color="C1", label="data (Carlson, 1913)")
plt.plot(tt, logistic(tt, K, r, N0), label="logistic fit")
plt.plot(tt, N0 * np.exp(r * tt), "--", color="0.5", label="exponential, same $r$")
plt.axhline(K, color="C3", ls=":", label=f"$K\\approx{K:.0f}$")
plt.plot(t_star, K / 2, "s", color="C2", label="inflection $K/2$")
plt.ylim(0, 760); plt.xlabel("$t$ (hours)"); plt.ylabel("yeast amount")
plt.legend(loc="lower right")
plt.show()
