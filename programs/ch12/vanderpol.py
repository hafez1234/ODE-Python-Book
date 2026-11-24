# معادلة فان دير بول  x'' - mu (1 - x^2) x' + x = 0 : دورة حدية واحدة لكل mu > 0
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def vdp(mu):
    return lambda t, u: [u[1], mu * (1 - u[0]**2) * u[1] - u[0]]
fig, axs = plt.subplots(1, 2, figsize=(9.4, 3.6))
# يسار: mu = 1 ، مسار من الداخل وآخر من الخارج يقتربان من الدورة نفسها
X, V = np.meshgrid(np.linspace(-3.5, 3.5, 30), np.linspace(-4, 4, 30))
axs[0].streamplot(X, V, V, (1 - X**2) * V - X, density=0.8, color="#9DB0C4", linewidth=0.5, arrowsize=0.6)
for u0, c in [((0.1, 0), "C1"), ((3.2, 3.5), "C2")]:
    s = solve_ivp(vdp(1.0), [0, 30], u0, max_step=0.01)
    axs[0].plot(s.y[0], s.y[1], color=c, lw=1.4)
axs[0].set_xlim(-3.5, 3.5); axs[0].set_ylim(-4, 4); axs[0].set_xlabel("$x$"); axs[0].set_ylabel("$x'$")
axs[0].set_title(r"$\mu=1$", fontsize=11)
# يمين: الحالة المستقرة لثلاث قيم من mu
for k, mu in enumerate([0.1, 1.0, 5.0]):
    sol = solve_ivp(vdp(mu), [0, 250], [0.1, 0], method="LSODA", rtol=1e-9, atol=1e-11, dense_output=True)
    tt = np.linspace(200, 250, 50001); x = sol.sol(tt)[0]      # بعد زوال الأثر الابتدائي
    up = tt[1:][(x[1:] > 0) & (x[:-1] <= 0)]                    # عبور الصفر صعوداً
    print(f"mu = {mu}: amplitude = {x.max():.3f}, period = {np.mean(np.diff(up)):.3f}")
    t = np.linspace(0, 25, 3000)
    axs[1].plot(t, sol.sol(up[0] + t)[0], color=f"C{k}", lw=1.4, label=rf"$\mu={mu}$")
axs[1].set_xlabel("$t$ (after the transient)"); axs[1].set_ylabel("$x$"); axs[1].set_ylim(-2.3, 3.2)
axs[1].legend(fontsize=9, loc="upper center", ncol=3)
plt.tight_layout(); plt.show()
