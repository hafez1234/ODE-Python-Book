# متسلسلتا حل معادلة آيري y'' = x y ومقارنتهما بدالة آيري الدقيقة
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import airy

def airy_coeffs(a0, a1, N):
    a = np.zeros(N + 1); a[0], a[1] = a0, a1          # a2 = 0
    for n in range(3, N + 1):
        a[n] = a[n - 3] / (n * (n - 1))                  # a_n = a_{n-3} / (n (n-1))
    return a

y1c, y2c = airy_coeffs(1, 0, 70), airy_coeffs(0, 1, 70)
print("y1:", [f"{c:.6g}" for c in y1c[:10]])
print("y2:", [f"{c:.6g}" for c in y2c[:10]])

c1, c2 = airy(0)[0], -airy(0)[1]                          # Ai(0) و -Ai'(0)
X = np.linspace(-10, 3, 500)
fig, ax = plt.subplots()
ax.plot(X, airy(X)[0], "k", lw=3, alpha=0.3, label="Ai (exact)")
S = lambda N, x: c1 * np.polyval(y1c[:N + 1][::-1], x) - c2 * np.polyval(y2c[:N + 1][::-1], x)
for N in [10, 20, 40, 60, 70]:                            # N = درجة المجموع الجزئي
    ax.plot(X, S(N, X), lw=1.2, label=f"$N={N}$")
    print(f"N = {N:2d}: max error on [-6, 3] = {np.abs(S(N, X) - airy(X)[0])[X >= -6].max():.1e},"
          f"  error at x = -8: {abs(S(N, -8.0) - airy(-8.0)[0]):.1e}")
print(f"Ai(-8) = {airy(-8.0)[0]:.4f}")
ax.set_ylim(-0.6, 0.8); ax.set_xlabel("$x$"); ax.legend(fontsize=9, ncol=2)
plt.show()
