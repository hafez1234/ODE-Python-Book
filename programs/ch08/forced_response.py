# منحنى الاستجابة الترددية: السعة والطور للاهتزاز القسري المخمَّد
import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(0, 3, 600)                           # r = omega / omega0
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.3))
for z in [0.05, 0.1, 0.25, 0.5, 1.0]:
    M = 1 / np.sqrt((1 - r**2)**2 + (2 * z * r)**2)  # معامل التكبير X k / F0
    ph = np.arctan2(2 * z * r, 1 - r**2)             # زاوية التأخر
    a1.plot(r, M, label=rf"$\zeta={z}$")
    a2.plot(r, np.degrees(ph))
    if z < 1 / np.sqrt(2):
        print(f"zeta = {z:4}:  peak at r = {np.sqrt(1-2*z**2):.4f},  M_max = {1/(2*z*np.sqrt(1-z**2)):.3f}")
a1.set_ylim(0, 6); a1.set_xlabel(r"$\omega/\omega_0$"); a1.set_ylabel(r"$X k/F_0$"); a1.legend(fontsize=9)
a2.set_xlabel(r"$\omega/\omega_0$"); a2.set_ylabel(r"phase lag $\delta$ (deg)"); a2.set_yticks([0, 45, 90, 135, 180])
plt.tight_layout(); plt.show()
