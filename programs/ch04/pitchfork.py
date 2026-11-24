# تفرّع المذراة: y' = r y - y^3
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

f = lambda y, r: r * y - y**3
fprime = lambda y, r: r - 3 * y**2
for r in [-1.0, 1.0]:
    eq = [0.0] + ([-np.sqrt(r), np.sqrt(r)] if r > 0 else [])
    kinds = ["stable" if fprime(y, r) < 0 else "unstable" for y in eq]
    print(f"r = {r:+.0f}:", ", ".join(f"{y:+.0f} ({k})" for y, k in zip(eq, kinds)))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.3))
rn, rp = np.linspace(-1, 0, 50), np.linspace(0, 1, 100)
ax1.plot(rn, 0 * rn, color="C0", lw=2, label="stable")
ax1.plot(rp, 0 * rp, "--", color="C3", lw=2, label="unstable")
ax1.plot(rp, np.sqrt(rp), color="C0", lw=2)
ax1.plot(rp, -np.sqrt(rp), color="C0", lw=2)
ax1.set_xlabel("parameter $r$"); ax1.set_ylabel("equilibrium $y^*$")
ax1.set_title("pitchfork bifurcation"); ax1.legend(loc="upper left")
# منحنيات الحل عندما r = 1
for y0 in [-1.6, -0.5, -0.05, 0.05, 0.5, 1.6]:
    s = solve_ivp(lambda t, y: f(y, 1.0), [0, 6], [y0], max_step=0.02)
    ax2.plot(s.t, s.y[0], lw=1.5)
for ye in [-1, 0, 1]:
    ax2.axhline(ye, color="0.4", ls="--", lw=1)
ax2.set_xlabel("$t$"); ax2.set_ylabel("$y$"); ax2.set_title("solutions for $r=1$")
plt.tight_layout(); plt.show()
