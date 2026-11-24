# التفاعل والانتشار في حبيبة محفِّز: c'' = phi^2 c ،  c(-1) = c(1) = 1
import numpy as np
import matplotlib.pyplot as plt

xi = np.linspace(-1, 1, 300)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.3))
for phi in [0.5, 1, 2, 5]:
    a1.plot(xi, np.cosh(phi * xi) / np.cosh(phi), label=rf"$\phi={phi}$")
a1.set_xlabel(r"$\xi = x/L$"); a1.set_ylabel(r"$c/c_s$"); a1.legend(fontsize=9, ncol=4, loc="lower center", bbox_to_anchor=(0.5, 1.0), handlelength=1.2, columnspacing=0.8)

phi = np.logspace(-1, 2, 300)
eta = np.tanh(phi) / phi                       # معامل الفعالية
a2.loglog(phi, eta); a2.loglog(phi, 1 / phi, "--", color="gray", lw=1, label=r"$1/\phi$")
a2.set_xlabel(r"Thiele modulus $\phi$"); a2.set_ylabel(r"$\eta$"); a2.legend()
for p in [0.5, 1, 2, 5]:
    print(f"phi = {p:3}:  center c/cs = {1/np.cosh(p):.4f},  eta = {np.tanh(p)/p:.4f}")
plt.tight_layout(); plt.show()
