# حقل الاتجاه لسرعة جسم يسقط مع مقاومة الهواء: m v' = m g - k v
import numpy as np
import matplotlib.pyplot as plt

def slope_field(f, xlim, ylim, n=21):
    # الدالة نفسها من البرنامج slope_field.py
    X, Y = np.meshgrid(np.linspace(*xlim, n), np.linspace(*ylim, n))
    S = f(X, Y)
    ax, ay = xlim[1] - xlim[0], ylim[1] - ylim[0]   # مدى كل محور
    L = np.hypot(1 / ax, S / ay) * n / 0.7          # لتوحيد أطوال القطع
    plt.quiver(X, Y, 1 / L, S / L, angles="xy", scale_units="xy", scale=1,
               color="0.45", width=0.003, headwidth=0, headlength=0,
               headaxislength=0, pivot="mid")

m, g, k = 70.0, 9.81, 14.0                 # كتلة 70 كغ، معامل مقاومة 14 كغ/ث
vT = m * g / k                            # السرعة الحدية
print(f"terminal velocity = {vT:.1f} m/s")

slope_field(lambda t, v: g - (k / m) * v + 0 * t, (0, 30), (0, 80), n=19)
T = np.linspace(0, 30, 300)
for v0 in [0, 20, 70, 80]:
    plt.plot(T, vT + (v0 - vT) * np.exp(-k * T / m), lw=2)
plt.axhline(vT, color="C3", ls="--", label=f"$v_T={vT:.1f}$ m/s")
plt.xlim(0, 30); plt.ylim(0, 80)
plt.xlabel("$t$ (s)"); plt.ylabel("$v$ (m/s)"); plt.legend(loc="lower right")
plt.show()
