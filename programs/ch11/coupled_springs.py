# كتلتان وثلاثة نوابض: الأنماط الطبيعية وتبادل الطاقة
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

k, m, kc = 1.0, 1.0, 0.1                     # نابض الربط الأوسط أضعف
K = np.array([[-(k + kc), kc], [kc, -(k + kc)]]) / m
lam, V = np.linalg.eig(K)
lam, V = np.real_if_close(lam), np.real_if_close(V)   # يحذف الجزء التخيلي إن كان صفراً
print("eigenvalues of K:", lam, " -> omega =", np.sqrt(-lam))
print("modes:", [np.round(V[:, i] / abs(V[0, i]), 3) for i in range(2)])

def rhs(t, u):                              # u = (x1, x2, v1, v2)
    return [u[2], u[3], *(K @ u[:2])]
T = np.linspace(0, 120, 3000)
s = solve_ivp(rhs, [0, 120], [1, 0, 0, 0], t_eval=T, rtol=1e-9, atol=1e-11)
w1, w2 = np.sqrt(-lam[np.argmax(lam)]), np.sqrt(-lam[np.argmin(lam)])
print(f"energy swaps every pi/(w2 - w1) = {np.pi / (w2 - w1):.1f} time units")
fig, (a1, a2) = plt.subplots(2, 1, figsize=(7, 4), sharex=True)
a1.plot(T, s.y[0], lw=0.8); a1.set_ylabel("$x_1$")
a2.plot(T, s.y[1], lw=0.8, color="C1"); a2.set_ylabel("$x_2$"); a2.set_xlabel("$t$")
plt.tight_layout(); plt.show()
