# عائلة حلول y' = 2x والحل الخاص الذي يمر بالنقطة (1, 3)
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2.2, 2.2, 300)
for C in range(-4, 5):
    plt.plot(x, x**2 + C, color="0.75", lw=1)       # المنحنيات y = x^2 + C
C = 3 - 1**2                                       # من الشرط y(1) = 3
plt.plot(x, x**2 + C, color="C1", lw=2.5, label=r"$y=x^2+2$")
plt.plot(1, 3, "o", color="C3", ms=8, label="$(1,\\,3)$")
plt.ylim(-4, 8); plt.xlabel("$x$"); plt.ylabel("$y$"); plt.legend()
plt.show()
print("C =", C)
