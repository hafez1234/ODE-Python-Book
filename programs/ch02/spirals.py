# معادلة قابلة للتحويل إلى متجانسة: y' = (x + y - 2)/(x - y)
# بعد الإزاحة X = x - 1, Y = y - 1 تصبح الحلول لوالب لوغاريتمية r = A e^theta
import numpy as np
import matplotlib.pyplot as plt

x, y = np.meshgrid(np.linspace(-3, 5, 40), np.linspace(-3, 5, 40))
plt.streamplot(x, y, x - y, x + y - 2, color="0.8", density=1.1, linewidth=0.7,
               arrowsize=0.7)                     # خلفية: اتجاه الحلول
theta = np.linspace(-12, 2.2, 2000)
for A, col in zip([0.25, 0.5, 1.0, 2.0], ["C0", "C1", "C2", "C3"]):
    r = A * np.exp(theta)
    plt.plot(1 + r * np.cos(theta), 1 + r * np.sin(theta), color=col, lw=1.8,
             label=f"A = {A}")
plt.plot(1, 1, "ko", ms=5)
plt.xlim(-3, 5); plt.ylim(-3, 5); plt.gca().set_aspect("equal")
plt.xlabel("$x$"); plt.ylabel("$y$"); plt.legend(loc="lower right", fontsize=9)
plt.show()
