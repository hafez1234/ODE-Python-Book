# الرصاص في جسم الإنسان: الدم (1) والأنسجة (2) والعظام (3) ؛ الزمن بالأيام
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm

k21, k12, k31, k13, k01, k02 = 0.0111, 0.0124, 0.0039, 0.000035, 0.0211, 0.0162
I = 49.3                                           # ميكروغرام رصاص يومياً
A = np.array([[-(k01 + k21 + k31), k12, k13],
              [k21, -(k02 + k12), 0],
              [k31, 0, -k13]])
b = np.array([I, 0, 0])
lam = np.real_if_close(np.linalg.eigvals(A))   # يحذف الجزء التخيلي إن كان صفراً
print("eigenvalues (1/day):", [f"{v:#.3g}" for v in lam])
print("time scales 1/|lambda| (days):", [f"{v:.0f}" for v in 1 / np.abs(lam)])
xs = -np.linalg.solve(A, b)
print("equilibrium (micrograms):", np.round(xs, 0))

def x(t, x0=np.zeros(3)):                         # x = x* + e^{At}(x0 - x*)
    return xs + expm(A * t) @ (x0 - xs)
years = np.linspace(0, 40, 400)
X = np.array([x(365 * y) for y in years])
x40 = x(365 * 40)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.3))
for i, name in enumerate(["blood", "tissues", "bones"]):
    a1.semilogy(years[1:], X[1:, i] / 1000, label=name)
a1.set_xlabel("years of exposure"); a1.set_ylabel("lead (mg)"); a1.legend(fontsize=9)
# بعد توقف التعرض: نحل x' = A x من حالة السنة 40
Z = np.array([expm(A * 365 * y) @ x40 for y in np.linspace(0, 20, 200)])
for i in range(3):
    a2.semilogy(np.linspace(0, 20, 200), Z[:, i] / 1000)
a2.set_xlabel("years after exposure stops"); a2.set_ylabel("lead (mg, log)")
print(f"after 40 years: blood {x40[0]:.0f}, bones {x40[2]:.0f} micrograms")
print(f"20 years after stopping: bones keep {Z[-1, 2] / x40[2] * 100:.0f}% of their lead")
plt.tight_layout(); plt.show()
