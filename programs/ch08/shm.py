# الحركة التوافقية البسيطة: m x'' + k x = 0 وصيغة السعة والطور
import numpy as np
import matplotlib.pyplot as plt

m, k = 2.0, 40.0                       # كغ ، نيوتن/م
x0, v0 = 0.1, -0.5                     # إزاحة إلى الأسفل ، سرعة إلى الأعلى
w = np.sqrt(k / m)
c1, c2 = x0, v0 / w
A, phi = np.hypot(c1, c2), np.arctan2(c2, c1)   # arctan2 يختار الربع الصحيح
print(f"omega0 = {w:.4f} rad/s,  T = {2*np.pi/w:.4f} s")
print(f"A = {A:.4f} m,  phi = {phi:.4f} rad")
print(f"first pass through equilibrium: t = {(np.pi/2 + phi)/w:.4f} s")

t = np.linspace(0, 4, 800)
x = A * np.cos(w * t - phi)
E = 0.5 * m * (-A * w * np.sin(w * t - phi))**2 + 0.5 * k * x**2   # الطاقة الكلية
print(f"energy: min = {E.min():.6f} J, max = {E.max():.6f} J")
plt.plot(t, x)
plt.axhline(A, ls="--", color="gray", lw=1); plt.axhline(-A, ls="--", color="gray", lw=1)
plt.xlabel("$t$ (s)"); plt.ylabel("$x$ (m)")
plt.show()
