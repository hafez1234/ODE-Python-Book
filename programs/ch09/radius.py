# (1+x^2) y'' + x y' - y = 0 : المتسلسلة تساوي sqrt(1+x^2) لكنها تتقارب فقط على |x| < 1
import numpy as np
import matplotlib.pyplot as plt

def coeffs(a0, a1, N):
    a = np.zeros(N + 1); a[0], a[1] = a0, a1
    for n in range(N - 1):
        a[n + 2] = -(n - 1) * a[n] / (n + 2)      # علاقة التكرار
    return a

a = coeffs(1.0, 0.0, 40)
print("a0..a8 =", [float(round(c, 6)) + 0.0 for c in a[:9]])
X = np.linspace(-1.6, 1.6, 400)
for N in [4, 10, 20, 40]:
    S = np.polyval(a[:N + 1][::-1], X)            # المجموع الجزئي حتى x^N
    plt.plot(X, S, lw=1.3, label=f"$S_{{{N}}}$")
    print(f"N = {N:2d}:  error at x=0.5: {abs(np.polyval(a[:N+1][::-1], 0.5) - np.sqrt(1.25)):.1e}"
          f",  at x=1.2: {abs(np.polyval(a[:N+1][::-1], 1.2) - np.sqrt(2.44)):.1e}")
plt.plot(X, np.sqrt(1 + X**2), "k", lw=2.5, alpha=0.35, label=r"$\sqrt{1+x^2}$")
plt.axvspan(-1, 1, color="C2", alpha=0.07)
plt.ylim(0, 3); plt.xlabel("$x$"); plt.legend(ncol=3, fontsize=9)
plt.show()
