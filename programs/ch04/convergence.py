# مقارنة أويلر وأويلر المحسّنة (هيون) ورونج-كوتا الرابعة: الخطأ مقابل طول الخطوة
import numpy as np
import matplotlib.pyplot as plt

f = lambda x, y: x + y
exact = lambda x: 2 * np.exp(x) - x - 1

def euler_step(f, x, y, h):
    return y + h * f(x, y)

def heun_step(f, x, y, h):
    k1 = f(x, y)
    k2 = f(x + h, y + h * k1)
    return y + h / 2 * (k1 + k2)

def rk4_step(f, x, y, h):
    k1 = f(x, y)
    k2 = f(x + h / 2, y + h / 2 * k1)
    k3 = f(x + h / 2, y + h / 2 * k2)
    k4 = f(x + h, y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)

def solve(step, h, x_end=1.0):
    x, y = 0.0, 1.0
    for _ in range(round(x_end / h)):
        y = step(f, x, y, h)
        x += h
    return y

hs = np.array([0.2, 0.1, 0.05, 0.025, 0.0125])
print("     h      Euler        Heun         RK4")
errors = {}
for name, step in [("Euler", euler_step), ("Heun", heun_step), ("RK4", rk4_step)]:
    errors[name] = np.array([abs(solve(step, h) - exact(1.0)) for h in hs])
for i, h in enumerate(hs):
    print(f"{h:7.4f}  {errors['Euler'][i]:.3e}  {errors['Heun'][i]:.3e}  {errors['RK4'][i]:.3e}")
for name, e in errors.items():
    order = np.polyfit(np.log(hs), np.log(e), 1)[0]
    print(f"estimated order of {name}: {order:.2f}")
    plt.loglog(hs, e, "o-", label=f"{name}  (slope {order:.1f})")
plt.xlabel("step size $h$"); plt.ylabel("error at $x=1$"); plt.legend()
plt.show()
