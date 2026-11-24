# الفصل 3، التمرين 21: الخزان يفيض بعد امتلائه (الحجم 400 لتر ومعدل الخروج 6 لتر/دقيقة)
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
c_in, r_in = 0.2, 6.0

def rhs(t, A):
    if t < 150:                                  # المرحلة الأولى: V = 100 + 2t
        return [r_in * c_in - 4.0 * A[0] / (100 + 2 * t)]
    return [r_in * c_in - 6.0 * A[0] / 400.0]    # المرحلة الثانية: V = 400

s1 = solve_ivp(rhs, [0, 150], [0.0], rtol=1e-10, atol=1e-12, dense_output=True)
s2 = solve_ivp(rhs, [150, 400], [s1.y[0, -1]], rtol=1e-10, atol=1e-12, dense_output=True)
A150 = s1.y[0, -1]
print(f"A(150) = {A150:.4f} kg (exact 78.75)")
# الحل الدقيق للمرحلة الثانية: A = 80 - (80 - A150) exp(-(t-150)/ (400/6))
exact400 = 80 - (80 - A150) * np.exp(-(400 - 150) * 6 / 400)
print(f"A(400) = {s2.y[0, -1]:.4f} kg, exact {exact400:.4f}; concentration -> 0.2 kg/L")
t1, t2 = np.linspace(0, 150, 200), np.linspace(150, 400, 300)
plt.plot(t1, s1.sol(t1)[0] / (100 + 2 * t1), label="filling")
plt.plot(t2, s2.sol(t2)[0] / 400, label="overflowing")
plt.axhline(0.2, ls=":", color="k")
plt.xlabel("t (min)"); plt.ylabel("concentration (kg/L)"); plt.legend()
plt.savefig(os.path.join(HERE, "ex21.png"), dpi=120)
