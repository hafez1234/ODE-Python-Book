# تحريك نظام الكتلة والنابض المخمَّد وحفظه صورة متحركة GIF
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

w0, z = 2 * np.pi, 0.1
wd = w0 * np.sqrt(1 - z**2)
x = lambda t: np.exp(-z * w0 * t) * (np.cos(wd * t) + z * w0 / wd * np.sin(wd * t))

def spring(y_mass, n=12):                      # نقاط خط متعرج يمثل النابض
    ys = np.linspace(3, y_mass + 0.4, 2 * n + 1)
    xs = np.zeros_like(ys); xs[1:-1:2] = 0.25; xs[2:-1:2] = -0.25
    return xs, ys

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7, 3.4), gridspec_kw={"width_ratios": [1, 2.5]})
a1.set_xlim(-1, 1); a1.set_ylim(-1.8, 3.2); a1.axis("off")
a1.plot([-0.6, 0.6], [3, 3], "k", lw=3)
line, = a1.plot(*spring(0), color="C0", lw=1.5)
box = plt.Rectangle((-0.35, -0.4), 0.7, 0.8, color="C1")
a1.add_patch(box)
T = np.linspace(0, 3, 90)
a2.plot(T, x(T), color="0.8"); dot, = a2.plot([], [], "o", color="C1")
trace, = a2.plot([], [], color="C0")
a2.set_xlabel("$t$ (s)"); a2.set_ylabel("$x$")

def update(k):
    y = -x(T[k])                               # الموجب إلى الأسفل
    line.set_data(*spring(y)); box.set_y(y - 0.4)
    trace.set_data(T[:k+1], x(T[:k+1])); dot.set_data([T[k]], [x(T[k])])
    return line, box, trace, dot

anim = FuncAnimation(fig, update, frames=len(T), interval=33)
here = os.path.dirname(os.path.abspath(__file__))       # مسار ثابت مهما كان مجلد التشغيل
out = os.path.join(here, "..", "..", "figures", "ch08", "spring.gif")
os.makedirs(os.path.dirname(out), exist_ok=True)
anim.save(out, writer=PillowWriter(fps=30))
print("saved figures/ch08/spring.gif with", len(T), "frames")
update(len(T) // 4)                            # لقطة ثابتة للكتاب
plt.tight_layout(); plt.show()
