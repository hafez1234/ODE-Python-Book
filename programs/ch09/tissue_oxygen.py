# الأكسجين في نسيج أسطواني يستهلكه: c = cs I0(phi r/R) / I0(phi)
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import i0
from math import factorial

m = np.arange(12)
print(f"I0(3): series = {np.sum((1.5)**(2*m) / np.array([factorial(k)**2 for k in m])):.8f},"
      f"  scipy = {i0(3):.8f}")
r = np.linspace(-1, 1, 400)
for phi in [0.5, 1, 2, 3, 5]:
    c = i0(phi * r) / i0(phi)
    plt.plot(r, c, label=rf"$\phi={phi}$")
    print(f"phi = {phi}:  oxygen at centre = {1/i0(phi):.4f} c_s")
plt.axhline(0.1, ls=":", color="gray")
plt.xlabel("$r/R$"); plt.ylabel("$c/c_s$"); plt.legend(fontsize=9, ncol=5, loc="lower center", bbox_to_anchor=(0.5, 1.0), handlelength=1.2, columnspacing=0.8)
plt.show()
