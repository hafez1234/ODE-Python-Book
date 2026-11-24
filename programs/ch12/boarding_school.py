# إنفلونزا مدرسة داخلية (إنجلترا 1978): ملاءمة نموذج SIR للبيانات بالمربعات الصغرى
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares, brentq

N = 763                                              # عدد الطلاب
day = np.arange(1, 15)                               # 22 يناير = اليوم 1
bed = np.array([3, 8, 26, 76, 225, 298, 258, 233, 189, 128, 68, 29, 14, 4])

def model(p, t):
    beta, gamma = p
    rhs = lambda s, u: [-beta * u[0] * u[1] / N, beta * u[0] * u[1] / N - gamma * u[1]]
    return solve_ivp(rhs, [0, t[-1]], [N - 1, 1], t_eval=t, rtol=1e-8).y[1]

res = least_squares(lambda p: model(p, day) - bed, x0=[1.0, 0.3], bounds=([0, 0], [5, 5]))
beta, gamma = res.x
R0 = beta / gamma
print(f"beta = {beta:.3f} /day, gamma = {gamma:.3f} /day")
print(f"R0 = {R0:.2f},  mean infectious period 1/gamma = {1 / gamma:.2f} days")
print(f"RMS error = {np.sqrt(np.mean(res.fun**2)):.1f} boys")
r_inf = brentq(lambda r: 1 - r - np.exp(-R0 * r), 1e-6, 1)      # الحجم النهائي
print(f"predicted final size = {r_inf:.3f} N = {r_inf * N:.0f} boys   (observed: 512 ill)")

t = np.linspace(0, 16, 400)
fig, ax = plt.subplots(figsize=(6.2, 3.5))
ax.plot(t, model(res.x, t), label=rf"SIR fit: $\beta={beta:.2f},\ \gamma={gamma:.2f}$")
ax.plot(day, bed, "o", color="C1", ms=6, label="confined to bed (BMJ 1978)")
ax.set_xlabel("day (1 = 22 January 1978)"); ax.set_ylabel("number of boys")
ax.legend(fontsize=9); plt.tight_layout(); plt.show()
