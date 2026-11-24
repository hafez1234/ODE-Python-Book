# توزيع زمن المكوث لـ N خزان خلط متتالي: H(s) = 1/(tau s + 1)^N
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from math import factorial

t, s = sp.symbols('t s', positive=True)
tau = sp.symbols('tau', positive=True)
for N in [1, 2, 3]:
    E = sp.inverse_laplace_transform(1 / (tau * s + 1)**N, s, t)
    print(f"N = {N}:  E(t) = {sp.simplify(E)}")

theta_total = 1.0                                    # زمن المكوث الكلي ثابت
T = np.linspace(0, 3, 600)
for N in [1, 2, 4, 8, 20]:
    ti = theta_total / N
    E = T**(N - 1) * np.exp(-T / ti) / (ti**N * factorial(N - 1))
    plt.plot(T, E, label=f"$N={N}$")
plt.xlabel(r"$t/\bar t$"); plt.ylabel("$E(t)$"); plt.legend()
plt.show()
