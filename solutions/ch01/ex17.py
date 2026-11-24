# التمرين 1.17: ستة تكرارات لبيكار للمسألة y' = y ، y(0) = 1
# تظهر المجاميع الجزئية لمتسلسلة ماكلورين للدالة e^x ، ويتناقص الخطأ عند x = 1 بسرعة
import os
import numpy as np
import sympy as sp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
x, s = sp.symbols('x s')
phi = sp.Integer(1)
errors = []
for n in range(1, 7):
    phi = 1 + sp.integrate(phi.subs(x, s), (s, 0, x))
    err = abs(float(phi.subs(x, 1)) - np.e)
    errors.append(err)
    print(f"phi_{n} = {sp.expand(phi)}    |phi_{n}(1) - e| = {err:.2e}")

plt.semilogy(range(1, 7), errors, "o-")
plt.xlabel("$n$"); plt.ylabel(r"$|\phi_n(1)-e|$")
plt.savefig(os.path.join(HERE, "ex17.png"), dpi=120)
