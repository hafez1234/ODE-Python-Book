# التمرين 7.20: خزانان بتركيز داخل متغير 0.2(1 + 0.5 sin t)
# نحل النظام بـ solve_ivp ونقارن سعة التذبذب في الخزانين
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def rhs(t, z):
    x, y = z
    cin = 0.2 * (1 + 0.5 * np.sin(t))
    return [6 * cin + 0.02 * y - 0.08 * x, 0.08 * x - 0.08 * y]

T = np.linspace(0, 200, 8000)
s = solve_ivp(rhs, [0, 200], [0, 0], t_eval=T, rtol=1e-9, atol=1e-11)
late = T > 150
ampA = (s.y[0][late].max() - s.y[0][late].min()) / 2
ampB = (s.y[1][late].max() - s.y[1][late].min()) / 2
print(f"late-time oscillation amplitude: tank A = {ampA:.4f} kg, tank B = {ampB:.5f} kg")
print(f"ratio B/A = {ampB / ampA:.3f}")
# الخزان B يعمل مرشحاً: لا يصله التذبذب إلا عبر A فتصغر سعته كثيراً ويتأخر
# الطور ، أما المتوسط فيقترب من الاتزان نفسه 20 كغ
print(f"mean over t>150: A = {s.y[0][late].mean():.2f} kg, B = {s.y[1][late].mean():.2f} kg")
plt.plot(T, s.y[0], label="tank A"); plt.plot(T, s.y[1], "--", label="tank B")
plt.xlabel("$t$ (min)"); plt.ylabel("salt (kg)"); plt.legend()
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ex20_tanks.png"), dpi=120)
