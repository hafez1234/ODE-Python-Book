# الحل العددي بـ solve_ivp ومقارنته بالحل الدقيق
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def f(t, y):                    # الطرف الأيمن للمعادلة y' = f(t, y)
    return -2 * y

sol = solve_ivp(f, [0, 3], [3.0], t_eval=np.linspace(0, 3, 16))
exact = 3 * np.exp(-2 * sol.t)
print("max error =", np.max(np.abs(sol.y[0] - exact)))

tt = np.linspace(0, 3, 300)
plt.plot(tt, 3 * np.exp(-2 * tt), label="exact $3e^{-2t}$")
plt.plot(sol.t, sol.y[0], "o", label="solve_ivp")
plt.xlabel("$t$"); plt.ylabel("$y$"); plt.legend()
plt.show()
