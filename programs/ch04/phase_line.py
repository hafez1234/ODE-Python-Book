# خط الطور ومنحنيات الحل للمعادلة الذاتية y' = y (y - 1)(y - 3)
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def f(y):
    return y * (y - 1) * (y - 3)

def fprime(y, h=1e-6):                      # مشتقة عددية لاختبار الاستقرار
    return (f(y + h) - f(y - h)) / (2 * h)

equilibria = [0.0, 1.0, 3.0]
for ye in equilibria:
    kind = "stable" if fprime(ye) < 0 else "unstable"
    print(f"y* = {ye}:  f'(y*) = {fprime(ye):+.2f}  ->  {kind}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.6),
                               gridspec_kw={"width_ratios": [1, 3]})
# خط الطور: سهم لأعلى حيث f > 0 ولأسفل حيث f < 0
ax1.axvline(0, color="k", lw=1)
for a, b in [(-0.8, 0), (0, 1), (1, 3), (3, 3.6)]:
    m = (a + b) / 2
    ax1.annotate("", (0, m + 0.15 * np.sign(f(m))), (0, m - 0.15 * np.sign(f(m))),
                 arrowprops=dict(arrowstyle="-|>", color="C1", lw=2))
for ye in equilibria:
    stable = fprime(ye) < 0
    ax1.plot(0, ye, "o", ms=9, color="C0", mfc="C0" if stable else "white", mew=2)
ax1.set_xlim(-1, 1); ax1.set_ylim(-0.8, 3.6); ax1.set_xticks([])
ax1.set_title("phase line"); ax1.set_ylabel("$y$")
# حدث نهائي: نوقف الحل عندما تتجاوز |y| القيمة 5
def blow_up(t, y):
    return abs(y[0]) - 5
blow_up.terminal = True                     # بدونها لا يتوقف الحل

# منحنيات الحل
for y0 in [-0.3, -0.05, 0.3, 0.7, 1.5, 2.5, 2.95, 3.05]:
    s = solve_ivp(lambda t, y: f(y), [0, 4], [y0], max_step=0.01,
                  events=blow_up)
    if s.status == 1:                       # 1 = أوقفه الحدث
        print(f"y0 = {y0:5.2f}: |y| reached 5 at t = {s.t_events[0][0]:.3f}")
    ax2.plot(s.t, s.y[0], lw=1.5)
for ye in equilibria:
    ax2.axhline(ye, color="0.4", ls="--", lw=1)
ax2.set_ylim(-0.8, 3.6); ax2.set_xlabel("$t$"); ax2.set_title("solutions")
plt.tight_layout(); plt.show()
