# الفصل 12، التمرين 29: نظام لورنز مع rho = 14 و rho = 28
# ثم زمن تباعد حلين إلى المسافة 1 لفروق ابتدائية 1e-4, 1e-8, 1e-12
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
sigma, beta = 10.0, 8.0 / 3.0

def lorenz(rho):
    return lambda t, u: [sigma * (u[1] - u[0]), u[0] * (rho - u[2]) - u[1], u[0] * u[1] - beta * u[2]]

fig, axes = plt.subplots(1, 2, figsize=(10, 3.6))
for ax, rho in zip(axes, [14.0, 28.0]):
    sol = solve_ivp(lorenz(rho), [0, 50], [1.0, 1.0, 1.0], rtol=1e-10, atol=1e-12, max_step=0.01)
    ax.plot(sol.y[0], sol.y[2], lw=0.5)
    ax.set_title(rf"$\rho={rho:g}$"); ax.set_xlabel("$x$"); ax.set_ylabel("$z$")
    print(f"rho = {rho:g}: final state {np.round(sol.y[:, -1], 3)}")
plt.tight_layout(); plt.savefig(os.path.join(HERE, "ex29.png"), dpi=120)

lam = 0.906                                    # أس ليابونوف المعروف تقريباً
u0 = np.array([1.0, 1.0, 1.0])
base = solve_ivp(lorenz(28.0), [0, 20], u0, rtol=1e-12, atol=1e-14, dense_output=True)
u0 = base.sol(20.0)                            # نبدأ من نقطة على الجاذب
t = np.linspace(0, 60, 60001)
ref = solve_ivp(lorenz(28.0), [0, 60], u0, t_eval=t, rtol=1e-12, atol=1e-14).y
for d0 in [1e-4, 1e-8, 1e-12]:
    pert = solve_ivp(lorenz(28.0), [0, 60], u0 + np.array([d0, 0, 0]), t_eval=t, rtol=1e-12, atol=1e-14).y
    dist = np.linalg.norm(pert - ref, axis=0)
    T = t[np.argmax(dist > 1.0)]
    print(f"delta0 = {d0:.0e}: separation reaches 1 at t = {T:.2f};  "
          f"formula ln(1/delta0)/lambda = {np.log(1 / d0) / lam:.2f}")
# ملاحظة: الفرق 1e-12 قريب من دقة الحل العددي نفسه، فالنتيجة تقريبية
