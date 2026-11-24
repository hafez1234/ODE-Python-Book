# الفصل 12، التمرين 27: التحقق العددي من مبدأ فولتيرا
# x' = (a - eps) x - b x y ,  y' = -(c + eps) y + d x y  مع a=1, b=0.5, c=0.75, d=0.25
import numpy as np
from scipy.integrate import solve_ivp

a, b, c, d = 1.0, 0.5, 0.75, 0.25
for eps in [0.0, 0.25, 0.5]:
    f = lambda t, u: [(a - eps) * u[0] - b * u[0] * u[1], -(c + eps) * u[1] + d * u[0] * u[1]]
    # حدث: عبور y لقيمة الاتزان صعوداً يحدد بداية كل دورة
    ystar = (a - eps) / b
    cross = lambda t, u: u[1] - ystar
    cross.direction = 1
    sol = solve_ivp(f, [0, 60], [4.0, 1.0], events=cross, dense_output=True,
                    rtol=1e-11, atol=1e-12)
    t0, t1 = sol.t_events[0][0], sol.t_events[0][1]          # دورة كاملة
    tt = np.linspace(t0, t1, 20001)
    X, Y = sol.sol(tt)
    xbar, ybar = np.trapezoid(X, tt) / (t1 - t0), np.trapezoid(Y, tt) / (t1 - t0)
    print(f"eps = {eps:4.2f}: period {t1 - t0:.4f}, mean x = {xbar:.5f} (formula {(c + eps) / d:.5f}), "
          f"mean y = {ybar:.5f} (formula {(a - eps) / b:.5f})")
