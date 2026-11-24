# التعبير الجيني: mRNA ثم البروتين.  m' = km - gm m ،  p' = kp m - gp p
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

km, gm, kp, gp = 10.0, 1.0, 5.0, 0.25
# الوحدة: km جزيء لكل ساعة، والثوابت الثلاثة الأخرى لكل ساعة
p_star = kp * km / (gm * gp)                   # قيمة الاتزان للبروتين

def p_exact(t):                                # حل  p'' + (gm+gp) p' + gm gp p = kp km
    return p_star * (1 + (gp * np.exp(-gm * t) - gm * np.exp(-gp * t)) / (gm - gp))

t = np.linspace(0, 30, 600)
s = solve_ivp(lambda t, z: [km - gm * z[0], kp * z[0] - gp * z[1]], [0, 30], [0, 0],
              t_eval=t, rtol=1e-10, atol=1e-10)
print(f"p* = {p_star:.0f} proteins,  max error = {np.abs(s.y[1] - p_exact(t)).max():.1e}")
t90 = t[np.argmax(p_exact(t) >= 0.9 * p_star)]
print(f"time to reach 90% of p*: {t90:.2f} h")

fig, ax = plt.subplots()
ax.plot(t, s.y[1], label="protein $p(t)$")
ax.axhline(p_star, ls="--", color="gray", lw=1)
ax.set_xlabel("$t$ (h)"); ax.set_ylabel("protein")
ax2 = ax.twinx(); ax2.grid(False)
ax2.plot(t, s.y[0], color="C1", label="mRNA $m(t)$"); ax2.set_ylabel("mRNA")
ax2.spines["right"].set_visible(True)
fig.legend(loc="center right", bbox_to_anchor=(0.86, 0.45))
plt.show()
