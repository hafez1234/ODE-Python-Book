# البندول غير الخطي: الدور بدلالة السعة ، وصورة الطور
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import ellipk
from scipy.integrate import solve_ivp

g, L = 9.81, 1.0
T0 = 2 * np.pi * np.sqrt(L / g)

def period_exact(th0):                          # ellipk(m) حيث m = k^2
    return 4 * np.sqrt(L / g) * ellipk(np.sin(th0 / 2)**2)

def period_numeric(th0):                        # زمن ربع دورة: من th0 حتى th = 0
    ev = lambda t, u: u[0]; ev.terminal = True; ev.direction = -1
    s = solve_ivp(lambda t, u: [u[1], -g / L * np.sin(u[0])], [0, 10], [th0, 0],
                  events=ev, rtol=1e-11, atol=1e-12)
    return 4 * s.t_events[0][0]

for deg in [10, 30, 60, 90, 150]:
    th = np.radians(deg)
    print(f"theta0 = {deg:3d} deg:  T/T0 exact = {period_exact(th)/T0:.4f},"
          f"  numeric = {period_numeric(th)/T0:.4f},  1+th^2/16 = {1+th**2/16:.4f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.4))
th = np.linspace(0.01, np.radians(175), 300)
a1.plot(np.degrees(th), period_exact(th) / T0, label="exact")
a1.plot(np.degrees(th), 1 + th**2 / 16, "--", label=r"$1+\theta_0^2/16$")
a1.set_xlabel(r"$\theta_0$ (deg)"); a1.set_ylabel("$T/T_0$"); a1.legend()

TH, W = np.meshgrid(np.linspace(-2 * np.pi, 2 * np.pi, 400), np.linspace(-7, 7, 300))
E = 0.5 * W**2 - g / L * np.cos(TH)                          # الطاقة ثابتة على المسارات
a2.contour(TH, W, E, levels=np.linspace(-9.5, 25, 18), colors="C0", linewidths=0.8)
a2.contour(TH, W, E, levels=[g / L], colors="C3", linewidths=1.8)   # الفاصل
a2.set_xlabel(r"$\theta$"); a2.set_ylabel(r"$\theta'$")
a2.set_xticks([-2*np.pi, -np.pi, 0, np.pi, 2*np.pi])
a2.set_xticklabels([r"$-2\pi$", r"$-\pi$", "0", r"$\pi$", r"$2\pi$"])
plt.tight_layout(); plt.show()
