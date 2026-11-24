# تحديد رتبة التفاعل من البيانات بالرسوم الخطية الثلاثة
import numpy as np
import matplotlib.pyplot as plt

t = np.array([0, 50, 100, 150, 200, 300, 400, 500, 600])          # ثانية
C = np.array([0.100, 0.0716, 0.0558, 0.0457, 0.0387,
              0.0296, 0.0240, 0.0201, 0.0174])                     # mol/L

fig, ax = plt.subplots(1, 3, figsize=(9, 2.9))
names = ["[A]", "ln[A]", "1/[A]"]
for a, y, lab, name in zip(ax, [C, np.log(C), 1 / C], ["$[A]$", r"$\ln[A]$", "$1/[A]$"], names):
    m, b = np.polyfit(t, y, 1)                                     # أفضل خط مستقيم
    r2 = np.corrcoef(t, y)[0, 1]**2
    a.plot(t, y, "o", color="C1"); a.plot(t, m * t + b)
    a.set_xlabel("$t$ (s)"); a.set_title(f"{lab}   $R^2$ = {r2:.4f}")
    print(f"{name:6s} slope = {m: .3e}   R^2 = {r2:.5f}")
plt.tight_layout(); plt.show()
k = np.polyfit(t, 1 / C, 1)[0]
print(f"second order: k = {k:.4f} L/(mol s),  t_1/2 = {1/(k*C[0]):.1f} s")
