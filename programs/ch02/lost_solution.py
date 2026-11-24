# الحلول المفقودة: y' = y^2 - 4 وحلاها الثابتان y = 2 و y = -2
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-1.5, 1.5, 600)
for C in [-3, -1, -0.3, 0.3, 1, 3]:
    with np.errstate(divide="ignore", invalid="ignore"):
        y = 2 * (1 + C * np.exp(4 * x)) / (1 - C * np.exp(4 * x))
    y[np.abs(y) > 6] = np.nan                     # نخفي القفزات عند الانفجار
    plt.plot(x, y, color="C0", lw=1.4)
plt.axhline(2, color="C1", lw=2.5, label="$y=2$  (C = 0)")
plt.axhline(-2, color="C3", lw=2.5, ls="--", label="$y=-2$  (lost)")
plt.ylim(-6, 6); plt.xlabel("$x$"); plt.ylabel("$y$"); plt.legend(loc="upper left")
plt.show()
