# عدم الوحدانية: للمسألة y' = 3 y^(2/3), y(0) = 0 عدد لا نهائي من الحلول
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-1, 3, 400)
plt.plot(x, 0 * x, lw=2.5, label="$y=0$")
plt.plot(x, x**3, lw=2.5, label="$y=x^3$")
for c in [0.5, 1.0, 1.5]:
    y = np.where(x < c, 0, (x - c)**3)             # حل مركّب من قطعتين
    plt.plot(x, y, "--", lw=1.6, label=f"c = {c}")
plt.plot(0, 0, "ko", ms=7)
plt.ylim(-1, 8); plt.xlabel("$x$"); plt.ylabel("$y$"); plt.legend()
plt.show()
