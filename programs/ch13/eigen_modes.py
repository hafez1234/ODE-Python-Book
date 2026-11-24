# مسألة القيم الذاتية  y'' + lambda y = 0 ,  y(0) = y(1) = 0 : الأنماط وتعامدها
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad

x = np.linspace(0, 1, 400)
fig, ax = plt.subplots(figsize=(7.4, 3.2))
for n in range(1, 5):
    ax.plot(x, np.sin(n * np.pi * x), lw=1.6, label=rf"$n={n}:\ \lambda={n}^2\pi^2$")
ax.axhline(0, color="k", lw=0.6)
ax.set_xlabel("$x$"); ax.set_ylabel(r"$y_n=\sin n\pi x$")
ax.legend(fontsize=9, loc="center left", bbox_to_anchor=(1.01, 0.5))
# مصفوفة الجداءات الداخلية  <y_m, y_n> = integral y_m y_n dx
G = np.array([[quad(lambda s: np.sin(m * np.pi * s) * np.sin(n * np.pi * s), 0, 1)[0]
               for n in range(1, 5)] for m in range(1, 5)])
print("inner products <y_m, y_n>:")
print(np.round(G, 10) + 0)
plt.tight_layout(); plt.show()
