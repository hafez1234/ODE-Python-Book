# جرعات دوائية متكررة: x' = -k x + D * sum delta(t - nT)
import numpy as np
import matplotlib.pyplot as plt

k = np.log(2) / 6.0                    # عمر النصف 6 ساعات
D, T, N = 100.0, 8.0, 8                # 100 ملغ كل 8 ساعات
t = np.linspace(0, N * T, 2000)
x = sum(D * np.exp(-k * (t - n * T)) * (t >= n * T) for n in range(N))
r = np.exp(-k * T)
print(f"accumulation factor R = 1/(1 - e^(-kT)) = {1/(1-r):.4f}")
print(f"steady state: peak = {D/(1-r):.1f} mg,  trough = {D*r/(1-r):.1f} mg")
plt.plot(t, x)
plt.axhline(D / (1 - r), ls="--", color="gray", lw=1); plt.axhline(D * r / (1 - r), ls=":", color="gray", lw=1)
plt.ylim(0, 190); plt.xlabel("$t$ (h)"); plt.ylabel("drug in body (mg)")
plt.show()
