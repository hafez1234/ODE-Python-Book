# الفروق المنتهية:  y'' = y + x ,  y(0) = y(1) = 0  ونظام ثلاثي القطر
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import solve_banded

exact = lambda x: np.sinh(x) / np.sinh(1) - x
def fd(N):                                      # N فترة ، N-1 مجهول داخلي
    h = 1 / N
    x = np.linspace(0, 1, N + 1)
    ab = np.zeros((3, N - 1))                   # الأقطار الثلاثة بصيغة solve_banded
    ab[0, 1:] = 1; ab[1, :] = -(2 + h**2); ab[2, :-1] = 1
    y = np.zeros(N + 1)
    y[1:-1] = solve_banded((1, 1), ab, h**2 * x[1:-1])
    return x, y
print("   N      h        max error    ratio")
prev = None
for N in [4, 8, 16, 32, 64, 128]:
    x, y = fd(N)
    e = np.max(np.abs(y - exact(x)))
    print(f"{N:4d}  {1 / N:.5f}   {e:.3e}   " + (f"{prev / e:.2f}" if prev else ""))
    prev = e
x, y = fd(4)
print("N = 4 values:", np.round(y[1:-1], 6))
fig, ax = plt.subplots(figsize=(6.2, 3.3))
xx = np.linspace(0, 1, 200)
ax.plot(xx, exact(xx), label="exact")
ax.plot(x, y, "o--", ms=7, lw=1, label="finite differences, $h=1/4$")
ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.legend(fontsize=9)
plt.tight_layout(); plt.show()
