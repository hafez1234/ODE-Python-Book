# الالتفاف ومبدأ دوهاميل: y'' + y = g(t) من السكون حلها y = (sin * g)(t)
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

t, tau = sp.symbols('t tau', positive=True)
conv = sp.integrate(sp.sin(2 * tau) * sp.sin(2 * (t - tau)), (tau, 0, t))
print("sin2t * sin2t =", sp.simplify(conv))

# استجابة المهتز لقوة كيفية بالالتفاف العددي
g = lambda x: np.exp(-x) * np.sin(3 * x)
T = np.linspace(0, 10, 2001); dt = T[1] - T[0]
y_conv = np.convolve(np.sin(T), g(T))[:len(T)] * dt
s = solve_ivp(lambda x, u: [u[1], g(x) - u[0]], [0, 10], [0, 0], t_eval=T, rtol=1e-10, atol=1e-12)
print(f"max |convolution - solve_ivp| = {np.abs(y_conv - s.y[0]).max():.1e}  (step dt = {dt})")
