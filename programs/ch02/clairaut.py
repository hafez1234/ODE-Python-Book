# معادلة كليرو y = x p - p^2 : عائلة مستقيمات y = Cx - C^2 وغلافها y = x^2/4
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-4, 4, 200)
for C in np.linspace(-2, 2, 17):
    plt.plot(x, C * x - C**2, color="C0", lw=0.9, alpha=0.8)
plt.plot(x, x**2 / 4, color="C1", lw=3, label=r"singular solution $y=x^2/4$")
plt.ylim(-4, 4); plt.xlim(-4, 4); plt.gca().set_aspect("equal")
plt.xlabel("$x$"); plt.ylabel("$y$"); plt.legend(loc="lower right")
plt.show()
