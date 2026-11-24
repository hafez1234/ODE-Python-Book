# الفصل 4، التمرين 20: رتب أويلر وهيون و RK4 للمسألة y' = -2 x y, y(0) = 1
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
f = lambda x, y: -2 * x * y
exact = lambda x: np.exp(-x**2)

def euler(x, y, h): return y + h * f(x, y)
def heun(x, y, h):
    k1 = f(x, y); k2 = f(x + h, y + h * k1); return y + h / 2 * (k1 + k2)
def rk4(x, y, h):
    k1 = f(x, y); k2 = f(x + h/2, y + h/2 * k1)
    k3 = f(x + h/2, y + h/2 * k2); k4 = f(x + h, y + h * k3)
    return y + h / 6 * (k1 + 2*k2 + 2*k3 + k4)

def solve(step, h, X=1.0):
    x, y = 0.0, 1.0
    for _ in range(round(X / h)):
        y = step(x, y, h); x += h
    return y

hs = np.array([0.1, 0.05, 0.025, 0.0125, 0.00625])
for name, step in [("Euler", euler), ("Heun", heun), ("RK4", rk4)]:
    e = np.array([abs(solve(step, h) - exact(1.0)) for h in hs])
    p = np.polyfit(np.log(hs), np.log(e), 1)[0]
    print(f"{name:5s}: errors {', '.join(f'{v:.2e}' for v in e)}  -> order {p:.2f}")
    plt.loglog(hs, e, "o-", label=f"{name} (slope {p:.2f})")
plt.xlabel("h"); plt.ylabel("error at x = 1"); plt.legend()
plt.savefig(os.path.join(HERE, "ex20.png"), dpi=120)
