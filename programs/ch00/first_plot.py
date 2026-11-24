# رسم عائلة من المنحنيات: y = C exp(-t)
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 4, 200)
for C in [-2, -1, 0, 1, 2, 3]:
    plt.plot(t, C * np.exp(-t), label=f"C = {C}")

plt.xlabel("$t$")
plt.ylabel("$y$")
plt.title(r"Family of curves $y = C\,e^{-t}$")
plt.legend(ncol=3)
plt.show()
