# انفجار الحل في زمن منتهٍ: y' = y^2, y(0) = 1 وحلها y = 1/(1 - x)
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

sol = solve_ivp(lambda x, y: y**2, [0, 2], [1.0], rtol=1e-8)
print("solver status :", sol.status, "-", sol.message)
print("last x reached:", sol.t[-1], "  y there =", sol.y[0, -1])

x = np.linspace(0, 0.97, 300)
plt.plot(x, 1 / (1 - x), label=r"$y=\dfrac{1}{1-x}$")
plt.axvline(1, color="C3", ls="--", label="$x=1$")
plt.ylim(0, 30); plt.xlim(0, 1.1); plt.xlabel("$x$"); plt.ylabel("$y$"); plt.legend()
plt.show()
