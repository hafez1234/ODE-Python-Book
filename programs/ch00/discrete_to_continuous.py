# من المعادلة الفرقية إلى المعادلة التفاضلية:
# نحدّث العدد كل dt بالقاعدة  N_new = N + r N dt  ونصغّر dt تدريجياً
import numpy as np
import matplotlib.pyplot as plt

r, N0, T = 0.5, 10.0, 6.0
for dt in [2.0, 1.0, 0.5, 0.1]:
    times, N = [0.0], [N0]
    while times[-1] < T - 1e-12:
        N.append(N[-1] + r * N[-1] * dt)
        times.append(times[-1] + dt)
    plt.plot(times, N, "o-", ms=3, lw=1.2, label=f"dt = {dt}")
    print(f"dt = {dt:4}:  N(6) = {N[-1]:8.2f}")

t = np.linspace(0, T, 200)
plt.plot(t, N0 * np.exp(r * t), "k--", lw=2, label=r"$10\,e^{0.5t}$")
print(f"exact    :  N(6) = {N0 * np.exp(r * T):8.2f}")
plt.xlabel("$t$"); plt.ylabel("$N$"); plt.legend()
plt.show()
