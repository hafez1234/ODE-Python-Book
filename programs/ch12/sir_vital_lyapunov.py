# SIR مع الولادات والوفيات: كل المسارات تتجه إلى الاتزان المتوطن ، و V تتناقص دائماً
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

beta, gamma, mu = 0.8, 0.2, 0.02                   # N = 1 (نسب من السكان)
# قيمة mu كبيرة عمداً للإيضاح (عمر متوسط 50 يوماً)
# للبشر mu نحو 1/(70*365) لكل يوم فتصبح الالتفافات أبطأ كثيراً
R0 = beta / (gamma + mu)
Ss, Is = 1 / R0, mu * (R0 - 1) / beta
print(f"R0 = {R0:.3f},  endemic equilibrium S* = {Ss:.4f}, I* = {Is:.4f}")
J = np.array([[-beta * Is - mu, -beta * Ss], [beta * Is, beta * Ss - gamma - mu]])
print("eigenvalues at (S*, I*):", np.round(np.linalg.eigvals(J), 4))
f = lambda t, u: [mu - beta * u[0] * u[1] - mu * u[0], beta * u[0] * u[1] - (gamma + mu) * u[1]]
V = lambda S, I: S - Ss * np.log(S) + I - Is * np.log(I)

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.6))
t = np.linspace(0, 400, 8001)
for u0 in [(0.99, 0.01), (0.6, 0.3), (0.3, 0.02), (0.15, 0.4)]:
    S, I = solve_ivp(f, [0, 400], u0, t_eval=t, rtol=1e-10, atol=1e-12).y
    a1.plot(S, I, lw=1.3)
    Vt = V(S, I) - V(Ss, Is)
    a2.semilogy(t, Vt, lw=1.3)
    print(f"start {u0}: V decreasing everywhere? {np.all(np.diff(Vt) <= 1e-13)}")
a1.plot(Ss, Is, "ko", ms=5); a1.set_xlabel("$S$"); a1.set_ylabel("$I$")
a1.set_xlim(0, 1); a1.set_ylim(0, 0.45)
a2.set_xlim(0, 250); a2.set_xlabel("$t$"); a2.set_ylabel(r"$V-V(S^*,I^*)$"); a2.set_ylim(1e-8, 5)
plt.tight_layout(); plt.show()
