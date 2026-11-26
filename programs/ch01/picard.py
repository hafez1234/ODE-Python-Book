# تكرارات بيكار للمسألة y' = x + y, y(0) = 1  (الحل الدقيق 2e^x - x - 1)
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

x, s = sp.symbols('x s')
phi = sp.Integer(1)                               # التقريب الابتدائي phi_0 = y0
iterates = [phi]
for n in range(1, 5):
    phi = 1 + sp.integrate(s + phi.subs(x, s), (s, 0, x))   # صيغة بيكار
    iterates.append(sp.expand(phi))
    print(f"phi_{n}(x) =", iterates[-1])

exact = 2 * sp.exp(x) - x - 1
print("Taylor of exact:", sp.series(exact, x, 0, 6))

X = np.linspace(0, 2, 200)
# phi_0 ثابتة فتُرجع lambdify عدداً واحداً؛ الضرب في ones_like يجعله مصفوفة بطول X
for n, p in enumerate(iterates):
    plt.plot(X, sp.lambdify(x, p)(X) * np.ones_like(X), lw=1.3, label=f"$\\phi_{n}$")
plt.plot(X, 2 * np.exp(X) - X - 1, "k--", lw=2.2, label="exact")
plt.xlabel("$x$"); plt.ylabel("$y$"); plt.legend(ncol=2)
plt.show()
