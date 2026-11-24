# مدخل متقطع: y' + y = f(x), y(0) = 0 حيث f = 1 على [0, 1] و f = 0 بعد ذلك
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

f = lambda x: 1.0 if x <= 1 else 0.0
sol = solve_ivp(lambda x, y: f(x) - y, [0, 5], [0.0], max_step=0.01)

x = np.linspace(0, 5, 500)
exact = np.where(x <= 1, 1 - np.exp(-x), (np.e - 1) * np.exp(-x))
print("max |numeric - exact| =", np.abs(np.interp(x, sol.t, sol.y[0]) - exact).max())

plt.plot(x, exact, lw=2.5, label="$y(x)$")
plt.plot(x, [f(v) for v in x], "--", color="C1", label="input $f(x)$")
plt.xlabel("$x$"); plt.legend()
plt.show()
