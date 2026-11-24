# تفرّع السرج-العقدة في نموذج الحصاد: P' = r P (1 - P/K) - h
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

r, K = 0.5, 1000.0
hc = r * K / 4                                    # الحصاد الحرج
print("critical harvest h_c =", hc)
for h in [100, 125, 140]:
    disc = 1 - 4 * h / (r * K)
    if disc == 0:
        print(f"h = {h}: one semi-stable equilibrium at {K/2:.1f}")
    elif disc > 0:
        P1, P2 = K / 2 * (1 - np.sqrt(disc)), K / 2 * (1 + np.sqrt(disc))
        print(f"h = {h}: equilibria {P1:.1f} (unstable), {P2:.1f} (stable)")
    else:
        print(f"h = {h}: no equilibria -> collapse")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.4))
H = np.linspace(0, hc, 300)
ax1.plot(H, K / 2 * (1 + np.sqrt(1 - 4 * H / (r * K))), color="C0", label="stable")
ax1.plot(H, K / 2 * (1 - np.sqrt(1 - 4 * H / (r * K))), "--", color="C3", label="unstable")
ax1.plot(hc, K / 2, "ko")
ax1.set_xlabel("harvest rate $h$"); ax1.set_ylabel("equilibrium $P^*$")
ax1.set_title("bifurcation diagram"); ax1.legend()
def extinct(t, P):                        # حدث: انعدام المجتمع
    return P[0]
extinct.terminal = True                   # نوقف الحل عند P = 0
extinct.direction = -1                    # عند النزول فقط

for h, col in [(100, "C0"), (140, "C1")]:
    s = solve_ivp(lambda t, P: r * P * (1 - P / K) - h, [0, 40], [800], max_step=0.05,
                  events=extinct)
    if s.status == 1:
        print(f"h = {h}: population hits 0 at t = {s.t_events[0][0]:.2f} years")
    else:
        print(f"h = {h}: P(40) = {s.y[0][-1]:.1f}")
    ax2.plot(s.t, s.y[0], color=col, label=f"h = {h}")
ax2.set_ylim(0, 900); ax2.set_xlabel("$t$ (years)"); ax2.set_ylabel("$P$")
ax2.set_title("starting from $P_0=800$"); ax2.legend()
plt.tight_layout(); plt.show()
