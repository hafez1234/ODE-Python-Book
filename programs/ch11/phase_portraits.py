# صور الطور للأنظمة الخطية 2x2 : ستة أنواع
import numpy as np
import matplotlib.pyplot as plt

cases = [("stable node", [[-2, 0], [0, -1]]), ("unstable node", [[2, 1], [0, 1]]),
         ("saddle", [[1, 2], [3, 2]]), ("stable spiral", [[-1, -2], [2, -1]]),
         ("center", [[0, 1], [-4, 0]]), ("degenerate node", [[3, -1], [1, 1]])]
X, Y = np.meshgrid(np.linspace(-3, 3, 30), np.linspace(-3, 3, 30))
fig, axs = plt.subplots(2, 3, figsize=(9.5, 6.2))
for ax, (name, A) in zip(axs.flat, cases):
    A = np.array(A, float)
    U, W = A[0, 0] * X + A[0, 1] * Y, A[1, 0] * X + A[1, 1] * Y
    ax.streamplot(X, Y, U, W, density=0.9, color="C0", linewidth=0.7, arrowsize=0.8)
    lam, V = np.linalg.eig(A)
    lam = np.real_if_close(lam)   # يحذف الجزء التخيلي إن كان صفراً
    if np.isreal(lam).all():                          # الخطوط المستقيمة على المتجهات الذاتية
        for i in range(2):
            v = np.real(V[:, i]) * 5
            ax.plot([-v[0], v[0]], [-v[1], v[1]], color="C3", lw=1.5)
    ax.plot(0, 0, "ko", ms=4)
    ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_aspect("equal")
    ax.set_title(name, fontsize=10); ax.set_xticks([]); ax.set_yticks([])
    print(f"{name:16s} tr = {np.trace(A):5.1f}  det = {np.linalg.det(A):6.1f}  eig = {np.round(lam, 3)}")
plt.tight_layout(); plt.show()
