# دائرة RC: شحن المكثف ثم تفريغه، ودائرة RL
import numpy as np
import matplotlib.pyplot as plt

R, C, E = 2000.0, 500e-6, 12.0            # أوم، فاراد، فولت
tau = R * C
print(f"RC time constant = {tau} s")
print(f"charge after 1 tau: {100*(1-np.exp(-1)):.1f}%  after 5 tau: {100*(1-np.exp(-5)):.2f}%")

t = np.linspace(0, 8, 800)
vc = np.where(t < 4, E * (1 - np.exp(-t / tau)),                 # شحن حتى t = 4
              E * (1 - np.exp(-4 / tau)) * np.exp(-(t - 4) / tau))  # ثم تفريغ
L, R2 = 0.5, 10.0                          # هنري، أوم
i = E / R2 * (1 - np.exp(-R2 * t / L))

fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 3.1))
a1.plot(t, vc); a1.axvline(4, color="0.6", ls=":")
a1.set_title("RC: capacitor voltage"); a1.set_xlabel("$t$ (s)"); a1.set_ylabel("$V_C$ (V)")
a2.plot(t[t < 0.4], i[t < 0.4], color="C1"); a2.axhline(E / R2, color="C3", ls=":")
a2.set_title("RL: current"); a2.set_xlabel("$t$ (s)"); a2.set_ylabel("$i$ (A)")
plt.tight_layout(); plt.show()
