# طريقة منحنيات تساوي الميل للمعادلة y' = x + y : المنحنيات x + y = c خطوط مستقيمة
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3, 3, 100)
for c, col in zip([-2, -1, 0, 1, 2], ["C3", "C1", "C2", "C4", "C5"]):
    plt.plot(x, c - x, color=col, lw=1, ls="--")          # منحنى تساوي الميل x + y = c
    for x0 in np.linspace(-2.6, 2.6, 9):
        y0 = c - x0
        dx = 0.18 / np.sqrt(1 + c**2)
        plt.plot([x0 - dx, x0 + dx], [y0 - c * dx, y0 + c * dx], color=col, lw=2.2)
    plt.plot([], [], color=col, lw=2.2, label=f"$x+y={c}$  (slope ${c}$)")
plt.xlim(-3, 3); plt.ylim(-3, 3); plt.gca().set_aspect("equal")
plt.legend(loc="center left", bbox_to_anchor=(1.02, 0.5))
plt.xlabel("$x$"); plt.ylabel("$y$")
plt.show()
