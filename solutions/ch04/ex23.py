# الفصل 4، التمرين 23: إضافة آدمز-باشفورث الثنائية إلى مقارنة الطرق للمسألة y' = x + y
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
f = lambda x, y: x + y
exact1 = 2 * np.exp(1.0) - 2

def euler(x, y, h): return y + h * f(x, y)
def heun(x, y, h):
    k1 = f(x, y); k2 = f(x + h, y + h * k1); return y + h / 2 * (k1 + k2)
def rk4(x, y, h):
    k1 = f(x, y); k2 = f(x + h/2, y + h/2 * k1)
    k3 = f(x + h/2, y + h/2 * k2); k4 = f(x + h, y + h * k3)
    return y + h / 6 * (k1 + 2*k2 + 2*k3 + k4)

def one_step(step, h):
    x, y = 0.0, 1.0
    for _ in range(round(1 / h)):
        y = step(x, y, h); x += h
    return y

def ab2(h):
    n = round(1 / h); x = 0.0
    y_prev, y = 1.0, rk4(0.0, 1.0, h)
    f_prev = f(0.0, 1.0)
    for k in range(1, n):
        fk = f(k * h, y)
        y_prev, y = y, y + h / 2 * (3 * fk - f_prev)
        f_prev = fk
    return y

hs = np.array([0.1, 0.05, 0.025, 0.0125, 0.00625])
cost = {"Euler": 1, "Heun": 2, "RK4": 4, "AB2": 1}   # حسابات f لكل خطوة (تقريباً)
for name in ["Euler", "Heun", "RK4", "AB2"]:
    if name == "AB2":
        e = np.array([abs(ab2(h) - exact1) for h in hs])
    else:
        step = {"Euler": euler, "Heun": heun, "RK4": rk4}[name]
        e = np.array([abs(one_step(step, h) - exact1) for h in hs])
    p = np.polyfit(np.log(hs), np.log(e), 1)[0]
    print(f"{name:5s}: slope {p:.2f}")
    plt.loglog(hs, e, "o-", label=f"{name} (slope {p:.1f})")
plt.xlabel("h"); plt.ylabel("error at x = 1"); plt.legend()
plt.savefig(os.path.join(HERE, "ex23.png"), dpi=120)

# عدد حسابات f اللازمة لبلوغ خطأ 1e-4: نبحث عن أكبر n = 1/h يكفي
for name, solver in [("Heun", lambda h: one_step(heun, h)), ("AB2", ab2)]:
    n = 1
    while abs(solver(1.0 / n) - exact1) > 1e-4:
        n += 1
    evals = 2 * n if name == "Heun" else n + 4      # AB2: خطوة RK4 أولى ثم حساب واحد لكل خطوة
    print(f"{name}: n = {n} steps, about {evals} evaluations of f")
