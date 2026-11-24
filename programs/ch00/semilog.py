# رسمان متجاوران: النمو الأسي على مقياس عادي ومقياس لوغاريتمي
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 10, 200)
N = 50 * np.exp(0.5 * t)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 3.2))
ax1.plot(t, N)
ax1.set_title("linear scale")
ax1.set_xlabel("$t$"); ax1.set_ylabel("$N$")
ax2.semilogy(t, N, color="C1")            # محور رأسي لوغاريتمي
ax2.set_title("logarithmic scale")
ax2.set_xlabel("$t$")
plt.tight_layout()
plt.show()
