# طريقة آدمز-باشفورث الثنائية للمسألة y' = x + y, y(0) = 1 مع h = 0.1
import numpy as np

f = lambda x, y: x + y
exact = lambda x: 2 * np.exp(x) - x - 1

def rk4_step(x, y, h):
    k1 = f(x, y); k2 = f(x + h/2, y + h/2 * k1)
    k3 = f(x + h/2, y + h/2 * k2); k4 = f(x + h, y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)

def ab2(h, x_end):
    n = round(x_end / h)
    x = np.arange(n + 1) * h
    y = np.zeros(n + 1); y[0] = 1.0
    y[1] = rk4_step(x[0], y[0], h)           # قيمة البدء من RK4
    for k in range(1, n):                     # حساب واحد جديد لـ f في كل خطوة
        y[k+1] = y[k] + h / 2 * (3 * f(x[k], y[k]) - f(x[k-1], y[k-1]))
    return x, y

x, y = ab2(0.1, 0.3)
print("  n    x_n      y_n        exact      error")
for k in range(len(x)):
    print(f"{k:3d}  {x[k]:4.1f}  {y[k]:.7f}  {exact(x[k]):.7f}  {exact(x[k])-y[k]:.2e}")
print("error at x = 1 for decreasing h:")
for h in [0.1, 0.05, 0.025]:
    print(f"  h = {h:<6} error = {abs(ab2(h, 1.0)[1][-1] - exact(1.0)):.3e}")
