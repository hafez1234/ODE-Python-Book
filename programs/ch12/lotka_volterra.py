# نموذج لوتكا-فولتيرا: x فريسة ، y مفترس
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

a, b, c, d = 1.0, 0.5, 0.75, 0.25
f = lambda t, u: [a * u[0] - b * u[0] * u[1], -c * u[1] + d * u[0] * u[1]]
V = lambda x, y: d * x - c * np.log(x) + b * y - a * np.log(y)   # الكمية المحفوظة

# الدورة: نرصد عودة المسار إلى المستقيم y = a/b والفريسة تتزايد
cross = lambda t, u: u[1] - a / b
cross.direction = -1
x0 = [6.0, 2.0]
sol = solve_ivp(f, [0, 40], x0, events=cross, rtol=1e-10, atol=1e-12, dense_output=True)
T = sol.t_events[0][1] - sol.t_events[0][0]
tt = np.linspace(sol.t_events[0][0], sol.t_events[0][1], 20001)
xm, ym = [np.trapezoid(sol.sol(tt)[i], tt) / T for i in range(2)]
print(f"period T = {T:.4f}   (linear estimate 2*pi/sqrt(ac) = {2 * np.pi / np.sqrt(a * c):.4f})")
print(f"time averages: x = {xm:.4f}, y = {ym:.4f}   equilibrium: ({c / d:.1f}, {a / b:.1f})")
Vt = V(*sol.y)
print(f"V along orbit: min {Vt.min():.8f}, max {Vt.max():.8f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.6))
X, Y = np.meshgrid(np.linspace(0.05, 14, 400), np.linspace(0.05, 7, 400))
lev = V(c / d, a / b) + np.array([0.05, 0.25, 0.6, 1.1])
a1.contour(X, Y, V(X, Y), levels=lev, colors="C0", linewidths=1.3)
a1.plot(c / d, a / b, "ko", ms=5)
a1.set_xlabel("prey $x$"); a1.set_ylabel("predator $y$")
t = np.linspace(0, 30, 1500)
u = solve_ivp(f, [0, 30], x0, t_eval=t, rtol=1e-9).y
a2.plot(t, u[0], label="prey $x$"); a2.plot(t, u[1], label="predator $y$")
a2.axhline(xm, color="C0", ls=":", lw=1); a2.axhline(ym, color="C1", ls=":", lw=1)
a2.set_xlabel("$t$"); a2.set_ylim(0, 7.6); a2.legend(fontsize=9, loc="upper center", ncol=2)
plt.tight_layout(); plt.show()
