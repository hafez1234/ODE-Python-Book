# حبيبة أو نسيج باستهلاك ميكايلس-منتن:  c'' = phi^2 c / (1 + c/kappa) ,  c'(0) = 0 ,  c(1) = 1
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_bvp

bc = lambda ua, ub: np.array([ua[1], ub[0] - 1])   # تناظر في المركز وتركيز ثابت على السطح
x = np.linspace(0, 1, 41)

def pellet(phi, kappa, guess=None):
    # kappa = inf تعني الرتبة الأولى (الفصل 6)
    R = (lambda c: c) if np.isinf(kappa) else (lambda c: c / (1 + c / kappa))
    fun = lambda s, u: np.vstack([u[1], phi**2 * R(u[0])])
    y0 = guess if guess is not None else np.vstack([np.ones_like(x), np.zeros_like(x)])
    sol = solve_bvp(fun, bc, x, y0, tol=1e-8, max_nodes=20000)
    eta = sol.sol(1.0)[1] / (phi**2 * R(1.0))       # الفعالية من التدفق عند السطح
    return sol, eta

xx = np.linspace(0, 1, 200)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.4))
phi = 2.0
for kappa, col in [(0.1, "C0"), (1.0, "C1"), (np.inf, "C2")]:
    sol, eta = pellet(phi, kappa)
    R = (lambda c: c) if np.isinf(kappa) else (lambda c: c / (1 + c / kappa))
    eta_int = np.trapezoid(R(sol.sol(xx)[0]), xx) / R(1.0)   # تحقق بالتكامل المباشر
    lab = "first order" if np.isinf(kappa) else rf"$\kappa={kappa}$"
    a1.plot(xx, sol.sol(xx)[0], col, label=lab)
    print(f"phi = 2, kappa = {kappa}: c(0) = {sol.sol(0)[0]:.4f}, "
          f"eta = {eta:.4f} (integral {eta_int:.4f}), status {sol.status}")
print(f"first-order check: tanh(2)/2 = {np.tanh(2) / 2:.4f}, 1/cosh(2) = {1 / np.cosh(2):.4f}")
a1.set_xlabel("$x$ (center = 0, surface = 1)"); a1.set_ylabel("$c$")
a1.legend(fontsize=9); a1.set_title(r"concentration, $\phi=2$", fontsize=10)
# الفعالية بدلالة phi لعدة قيم من kappa (استمرار: كل حل تخمين للتالي)
phis = np.linspace(0.1, 10, 60)
for kappa, col in [(0.1, "C0"), (1.0, "C1"), (10.0, "C3")]:
    etas, guess = [], None
    for p in phis:
        sol, eta = pellet(p, kappa, guess)
        guess = sol.sol(x); etas.append(eta)
    a2.plot(phis, etas, col, label=rf"$\kappa={kappa}$")
a2.plot(phis, np.tanh(phis) / phis, "k--", lw=1.2, label=r"$\tanh\phi/\phi$")
a2.set_xlabel(r"$\phi$"); a2.set_ylabel(r"$\eta$"); a2.set_ylim(0, 1.05)
a2.legend(fontsize=9); a2.set_title("effectiveness factor", fontsize=10)
for kappa in [0.1, 1.0, 10.0]:
    print(f"kappa = {kappa}: eta(phi = 5) = {pellet(5.0, kappa)[1]:.4f}")
print(f"first order: eta(phi = 5) = {np.tanh(5) / 5:.4f}")
plt.tight_layout(); plt.show()
