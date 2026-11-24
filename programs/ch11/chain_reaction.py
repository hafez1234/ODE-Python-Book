# التفاعلات المتتالية A -> B -> C كنظام خطي 3x3
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm

k1, k2 = 2.0, 1.0
A = np.array([[-k1, 0, 0], [k1, -k2, 0], [0, k2, 0]])
lam, V = np.linalg.eig(A)
lam = np.real_if_close(lam)   # يحذف الجزء التخيلي إن كان صفراً
print("eigenvalues:", lam)
x0 = np.array([1.0, 0, 0])
t = np.linspace(0, 6, 300)
X = np.array([expm(A * s) @ x0 for s in t])
exact_B = 2 * (np.exp(-t) - np.exp(-2 * t))
print(f"max |B_expm - B_exact| = {np.abs(X[:, 1] - exact_B).max():.1e}")
print("total A+B+C stays", np.round(X.sum(axis=1).min(), 12), "to", np.round(X.sum(axis=1).max(), 12))
for i, name in enumerate("ABC"):
    plt.plot(t, X[:, i], label=f"[{name}]")
plt.xlabel("$t$"); plt.ylabel("concentration"); plt.legend()
plt.show()
