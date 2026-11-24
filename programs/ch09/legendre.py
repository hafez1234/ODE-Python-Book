# كثيرات حدود لجندر: الحساب والتعامد والرسم
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

x = sp.symbols('x')
for n in range(6):
    P = sp.legendre(n, x)
    ode = sp.simplify((1 - x**2) * P.diff(x, 2) - 2 * x * P.diff(x) + n * (n + 1) * P)
    print(f"P{n} = {sp.expand(P)}    (ODE residual {ode})")

print("int P2 P3 =", sp.integrate(sp.legendre(2, x) * sp.legendre(3, x), (x, -1, 1)),
      "  int P3^2 =", sp.integrate(sp.legendre(3, x)**2, (x, -1, 1)))
print("x^2 =", sp.Rational(1, 3), "P0 +", sp.Rational(2, 3), "P2 :",
      sp.expand(sp.Rational(1, 3) + sp.Rational(2, 3) * sp.legendre(2, x)))

X = np.linspace(-1, 1, 400)
for n in range(6):
    plt.plot(X, np.polynomial.legendre.Legendre.basis(n)(X), label=f"$P_{n}$")
plt.xlabel("$x$"); plt.legend(ncol=3, fontsize=9)
plt.show()
