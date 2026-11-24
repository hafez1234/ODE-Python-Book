# الفصل 4، التمرين 21: كرة تُقذف إلى أعلى مع مقاومة تربيعية c v|v|
# v موجبة إلى أعلى: m v' = -m g - c v |v|
import numpy as np
from scipy.integrate import solve_ivp

m, g, c, v0 = 0.5, 9.81, 0.01, 30.0

def rhs(t, z):                       # z = [الارتفاع, السرعة]
    h, v = z
    return [v, -g - c / m * v * abs(v)]

def top(t, z): return z[1]           # أقصى ارتفاع: v = 0
top.direction = -1
def ground(t, z): return z[0]        # العودة إلى الأرض
ground.terminal = True
ground.direction = -1

s = solve_ivp(rhs, [0, 20], [0.0, v0], events=[top, ground], rtol=1e-10, atol=1e-12)
t_top, h_top = s.t_events[0][0], s.y_events[0][0][0]
t_land, v_land = s.t_events[1][0], s.y_events[1][0][1]
print(f"max height {h_top:.3f} m at t = {t_top:.4f} s")
print(f"lands at t = {t_land:.4f} s with speed {abs(v_land):.3f} m/s")
print(f"terminal speed sqrt(mg/c) = {np.sqrt(m*g/c):.3f} m/s")
# تحقق تحليلي من مرحلة الصعود
vT = np.sqrt(m * g / c)
print(f"exact ascent: t_top = {vT/g*np.arctan(v0/vT):.4f} s, h_top = {vT**2/(2*g)*np.log(1+(v0/vT)**2):.3f} m")
