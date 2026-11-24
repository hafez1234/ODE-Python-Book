# أول برنامج: حساب نمو بكتيريا
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 5, 100)      # الزمن بالساعات
N = 100 * np.exp(0.7 * t)       # عدد الخلايا
print("N(5) =", round(N[-1], 2))

plt.plot(t, N, label=r"$N(t)=100e^{0.7t}$")
plt.xlabel("$t$ (hours)"); plt.ylabel("$N$")
plt.legend(); plt.show()
