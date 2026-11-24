# استهلاك الركيزة بحركية ميكايلس-منتن: S' = -Vmax S / (Km + S)
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.special import lambertw

Vmax, Km, S0 = 1.0, 2.0, 10.0          # mM/min, mM, mM
f = lambda t, S: -Vmax * S / (Km + S)
t = np.linspace(0, 20, 200)
num = solve_ivp(f, [0, 20], [S0], t_eval=t, rtol=1e-10, atol=1e-12)

# الحل الدقيق بدالة لامبرت W
exact = Km * np.real(lambertw(S0 / Km * np.exp((S0 - Vmax * t) / Km)))
print("max |numeric - exact| =", np.abs(num.y[0] - exact).max())
t_half = (S0 / 2 + Km * np.log(2)) / Vmax
print(f"time to consume half the substrate: {t_half:.3f} min")

plt.plot(t, exact, lw=2.5, label="exact (Lambert W)")
plt.plot(t[::10], num.y[0][::10], "o", label="solve_ivp")
plt.plot(t, np.maximum(S0 - Vmax * t, 0), ":", color="0.5", label="zero order, $S\\gg K_m$")
plt.plot(t, S0 * np.exp(-Vmax / Km * t), "--", color="0.5", label="first order, $S\\ll K_m$")
plt.ylim(0, 10.5); plt.xlabel("$t$ (min)"); plt.ylabel("$S$ (mM)"); plt.legend()
plt.show()
