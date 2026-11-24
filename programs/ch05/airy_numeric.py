# معادلة آيري y'' = x y : لا حل بالدوال الأولية، فنحلها عددياً كنظام من الرتبة الأولى
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.special import airy

def rhs(x, z):                  # z = [y, y']
    return [z[1], x * z[0]]

Ai0, Aip0, Bi0, Bip0 = airy(0.0)   # القيم عند x = 0 من مكتبة الدوال الخاصة
x = np.linspace(0, -10, 600)       # نحل نحو اليسار
x2 = np.linspace(0, 2, 100)
fig, ax = plt.subplots()
for (y0, yp0), name in [((Ai0, Aip0), "Ai"), ((Bi0, Bip0), "Bi")]:
    s = solve_ivp(rhs, [0, -10], [y0, yp0], t_eval=x, rtol=1e-10, atol=1e-12)
    s2 = solve_ivp(rhs, [0, 2], [y0, yp0], t_eval=x2, rtol=1e-10, atol=1e-12)
    exact = airy(x)[0] if name == "Ai" else airy(x)[2]
    print(f"{name}: max |numeric - scipy.special| on [-10, 0] = {np.abs(s.y[0]-exact).max():.1e}")
    ax.plot(np.r_[s.t[::-1], s2.t], np.r_[s.y[0][::-1], s2.y[0]], label=f"{name}$(x)$")
ax.set_ylim(-0.6, 1.2); ax.set_xlabel("$x$"); ax.legend()
plt.show()
