# نموذجا SIR و SEIR : المنحنيات ، القمة ، الحجم النهائي
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

N, beta, gamma, sigma = 10000, 0.5, 0.2, 0.2      # الزمن بالأيام
R0 = beta / gamma
def sir(t, u):
    S, I, R = u
    return [-beta * S * I / N, beta * S * I / N - gamma * I, gamma * I]
def seir(t, u):
    S, E, I, R = u
    return [-beta * S * I / N, beta * S * I / N - sigma * E, sigma * E - gamma * I, gamma * I]

t = np.linspace(0, 200, 4001)
S, I, R = solve_ivp(sir, [0, 200], [N - 1, 1, 0], t_eval=t, rtol=1e-9, atol=1e-9).y
k = np.argmax(I)
print(f"R0 = {R0}")
print(f"peak: day {t[k]:.1f}, I_max/N = {I[k] / N:.4f}   formula 1-(1+ln R0)/R0 = {1 - (1 + np.log(R0)) / R0:.4f}")
print(f"S at the peak / N = {S[k] / N:.4f}   (1/R0 = {1 / R0:.4f})")
r_inf = brentq(lambda r: 1 - r - np.exp(-R0 * r), 1e-6, 1)   # 1 - r = exp(-R0 r)
print(f"final size: simulation {R[-1] / N:.4f},  equation {r_inf:.4f}")
print(f"herd immunity threshold 1 - 1/R0 = {1 - 1 / R0:.0%}")
E2 = solve_ivp(seir, [0, 200], [N - 1, 0, 1, 0], t_eval=t, rtol=1e-9, atol=1e-9).y
k2 = np.argmax(E2[2])
print(f"SEIR peak: day {t[k2]:.1f}, I_max/N = {E2[2, k2] / N:.4f}, final size {E2[3, -1] / N:.4f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.5))
a1.plot(t, S / N, label="$S$"); a1.plot(t, I / N, label="$I$"); a1.plot(t, R / N, label="$R$")
a1.axhline(1 / R0, color="gray", ls=":", lw=1); a1.axvline(t[k], color="gray", ls=":", lw=1)
a1.text(125, 1 / R0 + 0.03, r"$S=N/R_0$", fontsize=10, color="gray")
a1.set_xlim(0, 150); a1.set_xlabel("day"); a1.set_ylabel("fraction of population"); a1.legend(fontsize=9)
a2.plot(t, I / N, label="SIR"); a2.plot(t, E2[2] / N, label="SEIR (latent 5 days)")
a2.plot(t, E2[1] / N, "--", lw=1.2, color="C2", label="exposed $E$ (SEIR)")
a2.set_xlim(0, 150); a2.set_xlabel("day"); a2.set_ylabel("infectious fraction"); a2.legend(fontsize=9)
plt.tight_layout(); plt.show()
