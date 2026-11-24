# ضربة مطرقة على نابض: y'' + y = A delta(t - t0) ، y(0) = 1 ، y'(0) = 0
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 4 * np.pi, 1000)
H = lambda x: np.heaviside(x, 1.0)
cases = [(np.pi, 1, r"hit at $t_0=\pi$"),
         (np.pi / 2, 1, r"hit at $t_0=\pi/2$"),
         (3 * np.pi / 2, 1, r"hit at $t_0=3\pi/2$")]
fig, axs = plt.subplots(1, 3, figsize=(9.5, 3), sharey=True)
for ax, (t0, A, title) in zip(axs, cases):
    y = np.cos(t) + A * np.sin(t - t0) * H(t - t0)            # الحل بلابلاس
    ax.plot(t, y); ax.axvline(t0, color="C3", ls=":", lw=1)
    ax.set_title(title, fontsize=9); ax.set_xlabel("$t$")
    print(f"t0 = {t0:.4f}, A = {A:+d}:  amplitude after the hit = {np.abs(y[t > t0 + 0.01]).max():.4f}")
axs[0].set_ylabel("$y$")
plt.tight_layout(); plt.show()
