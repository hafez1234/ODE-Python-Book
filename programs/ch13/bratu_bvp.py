# solve_bvp لمسألة براتو: التخمين الابتدائي يحدد أي الحلين نصل إليه
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_bvp

lam = 1.0
fun = lambda x, u: np.vstack([u[1], -lam * np.exp(u[0])])   # u = (y, y')
bc = lambda ua, ub: np.array([ua[0], ub[0]])                # y(0) = 0 ، y(1) = 0
x = np.linspace(0, 1, 11)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.4))
for amp, c in [(0.1, "C0"), (4.0, "C1")]:
    guess = np.vstack([amp * 4 * x * (1 - x), amp * 4 * (1 - 2 * x)])  # قطع مكافئ ارتفاعه amp
    sol = solve_bvp(fun, bc, x, guess, tol=1e-8, max_nodes=20000)
    xx = np.linspace(0, 1, 200)
    print(f"guess height {amp}: status {sol.status}, nodes {sol.x.size}, max y = {sol.sol(0.5)[0]:.6f}")
    a1.plot(xx, sol.sol(xx)[0], c, label=f"guess height {amp}")
    a1.plot(xx, amp * 4 * xx * (1 - xx), c, ls=":", lw=1)
a1.set_xlabel("$x$"); a1.set_ylabel("$y$"); a1.legend(fontsize=9)
# منحنى التفرع من الحل الدقيق:  lam = th^2 / (2 cosh^2(th/4)) ،  max y = 2 ln cosh(th/4)
th = np.linspace(0.01, 16, 800)
L = th**2 / (2 * np.cosh(th / 4)**2)
a2.plot(L, 2 * np.log(np.cosh(th / 4)))
k = np.argmax(L)
print(f"critical lambda_c = {L[k]:.5f}  at max y = {2 * np.log(np.cosh(th[k] / 4)):.4f}")
a2.plot(L[k], 2 * np.log(np.cosh(th[k] / 4)), "o", color="C3")
a2.axvline(1, color="gray", ls=":", lw=1)
a2.set_xlabel(r"$\lambda$"); a2.set_ylabel(r"$\max y=y(1/2)$"); a2.set_xlim(0, 4); a2.set_ylim(0, 6)
plt.tight_layout(); plt.show()
