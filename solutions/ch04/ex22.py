# الفصل 4، التمرين 22: ميكايلس-منتن لقيم مختلفة من Km
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
Vmax, S0 = 1.0, 10.0
t = np.linspace(0, 40, 400)
fig, ax = plt.subplots(1, 3, figsize=(11, 3.2), sharey=True)
for a, Km in zip(ax, [0.1, 2.0, 20.0]):
    s = solve_ivp(lambda t, S: -Vmax * S / (Km + S), [0, 40], [S0], t_eval=t, rtol=1e-9)
    zero = np.maximum(S0 - Vmax * t, 0)
    first = S0 * np.exp(-Vmax / Km * t)
    ez = np.abs(s.y[0] - zero).max(); e1 = np.abs(s.y[0] - first).max()
    print(f"Km = {Km:5.1f}: max error zero-order {ez:.3f}, first-order {e1:.3f} (S0/Km = {S0/Km:.1f})")
    a.plot(t, s.y[0], lw=2, label="numeric")
    a.plot(t, zero, ":", label="zero order"); a.plot(t, first, "--", label="first order")
    a.set_title(f"Km = {Km}"); a.set_xlabel("t")
ax[0].legend(); ax[0].set_ylim(0, 10.5)
plt.tight_layout(); plt.savefig(os.path.join(HERE, "ex22.png"), dpi=120)
# الخلاصة: الصفري جيد حين S0 >> Km، والأولي جيد حين S0 << Km
