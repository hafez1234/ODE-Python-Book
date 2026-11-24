# التمرين 8.23: بندول مخمَّد theta'' + 0.2 theta' + sin(theta) = 0 في صورة الطور
# المسارات تلتف نحو نقاط الاتزان المستقرة theta = 2 k pi
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

rhs = lambda t, u: [u[1], -0.2 * u[1] - np.sin(u[0])]
fig, ax = plt.subplots(figsize=(7, 4))
for th0 in np.linspace(-2 * np.pi, 2 * np.pi, 9):
    for w0 in [-3.0, 0.5, 3.0]:
        s = solve_ivp(rhs, [0, 60], [th0, w0], max_step=0.05)
        ax.plot(s.y[0], s.y[1], lw=0.8)
        k = np.round(s.y[0, -1] / (2 * np.pi))
        print(f"start ({th0:+.2f}, {w0:+.1f}) -> theta_end = {s.y[0, -1]:+.4f} = 2 pi * {k:+.0f}")
ax.set_xlabel(r"$\theta$"); ax.set_ylabel(r"$\theta'$")
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ex23_phase.png"))
