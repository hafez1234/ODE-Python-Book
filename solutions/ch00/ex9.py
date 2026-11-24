# التمرين 0.9: بيانات تركيز دواء في الدم على مقياس عادي ولوغاريتمي
# إذا وقعت النقاط على خط مستقيم في المقياس اللوغاريتمي فالاضمحلال أسي
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
t = np.array([0, 1, 2, 4, 6, 8])
C = np.array([10, 7.4, 5.5, 3.0, 1.6, 0.9])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 3.2))
ax1.plot(t, C, "o-"); ax1.set_title("linear scale")
ax2.semilogy(t, C, "o-"); ax2.set_title("logarithmic scale")
for ax in (ax1, ax2):
    ax.set_xlabel("$t$ (h)")
ax1.set_ylabel("$C$ (mg/L)")

# ميل الخط المستقيم لـ ln C يعطي ثابت الاضمحلال
slope, intercept = np.polyfit(t, np.log(C), 1)
print(f"ln C = {intercept:.3f} + ({slope:.4f}) t  ->  k = {-slope:.3f} 1/h")
print("half-life ~", round(np.log(2) / -slope, 2), "h")
plt.tight_layout()
plt.savefig(os.path.join(HERE, "ex9.png"), dpi=120)
