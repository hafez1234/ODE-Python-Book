# قفزة مظلية: تُفتح المظلة عند ارتفاع 1000 م — نستخدم الأحداث (events) في solve_ivp
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

m, g = 80.0, 9.81
c_free, c_chute = 0.27, 30.0             # معامل المقاومة قبل فتح المظلة وبعده
h0, h_open = 3000.0, 1000.0

def rhs(c):
    return lambda t, z: [-z[1], g - c(t) / m * z[1]**2]   # z = [الارتفاع, سرعة الهبوط]

T_open = 3.0                                # تنفتح المظلة تدريجياً خلال 3 ثوانٍ
def c_after(t1):
    return lambda t: c_free + (c_chute - c_free) * min(1.0, (t - t1) / T_open)

def reach(height):                          # حدث: الوصول إلى ارتفاع معين
    ev = lambda t, z: z[0] - height
    ev.terminal = True
    return ev

s1 = solve_ivp(rhs(lambda t: c_free), [0, 200], [h0, 0.0], events=reach(h_open), max_step=0.1)
t1, (hh, v1) = s1.t_events[0][0], s1.y_events[0][0]
s2 = solve_ivp(rhs(c_after(t1)), [t1, 1000], [hh, v1], events=reach(0.0), max_step=0.02)
t2, v2 = s2.t_events[0][0], s2.y_events[0][0][1]
print(f"parachute opens at t = {t1:.1f} s, speed {v1:.1f} m/s")
print(f"landing at t = {t2:.1f} s, speed {v2:.2f} m/s")
print(f"terminal speeds: free {np.sqrt(m*g/c_free):.1f}, chute {np.sqrt(m*g/c_chute):.2f} m/s")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 3.2))
for s, col in [(s1, "C0"), (s2, "C1")]:
    a1.plot(s.t, s.y[0], color=col); a2.plot(s.t, s.y[1], color=col)
for a in (a1, a2):
    a.axvline(t1, color="0.5", ls=":"); a.set_xlabel("$t$ (s)")
a1.set_ylabel("height (m)"); a2.set_ylabel("speed (m/s)")
plt.tight_layout(); plt.show()
