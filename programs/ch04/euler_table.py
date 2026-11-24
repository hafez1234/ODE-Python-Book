# طريقة أويلر خطوة بخطوة للمسألة y' = x + y, y(0) = 1 مع h = 0.1
import numpy as np

def f(x, y):
    return x + y

def euler(f, x0, y0, h, n):
    xs, ys = [x0], [y0]
    for _ in range(n):
        ys.append(ys[-1] + h * f(xs[-1], ys[-1]))   # y_{n+1} = y_n + h f(x_n, y_n)
        xs.append(xs[-1] + h)
    return np.array(xs), np.array(ys)

x, y = euler(f, 0.0, 1.0, 0.1, 5)
exact = 2 * np.exp(x) - x - 1
print("  n    x_n      y_n      exact     error")
for n in range(len(x)):
    print(f"{n:3d}  {x[n]:5.2f}  {y[n]:8.5f}  {exact[n]:8.5f}  {exact[n]-y[n]:8.5f}")
