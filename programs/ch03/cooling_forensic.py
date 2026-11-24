# الطب الشرعي: تقدير زمن الوفاة بقانون نيوتن للتبريد
import numpy as np
import matplotlib.pyplot as plt

Ta, T_normal = 21.0, 37.0          # حرارة الغرفة والحرارة الطبيعية للجسم
T1, T2 = 30.0, 28.0                # قياسان بفارق ساعة (الساعة 11 مساءً ثم 12)
k = np.log((T1 - Ta) / (T2 - Ta))  # ثابت التبريد لكل ساعة
t_before = np.log((T_normal - Ta) / (T1 - Ta)) / k   # الزمن قبل القياس الأول
print(f"k = {k:.4f} per hour")
print(f"time since death at first reading = {t_before:.2f} h")
h = 23 - t_before
print(f"estimated time of death = {int(h):02d}:{round(60*(h % 1)):02d}")

t = np.linspace(0, 12, 300)                      # ساعات منذ الوفاة
T = Ta + (T_normal - Ta) * np.exp(-k * t)
plt.plot(t, T)
plt.plot([t_before, t_before + 1], [T1, T2], "o", color="C1", ms=8,
         label="measurements")
plt.axhline(Ta, color="0.5", ls="--", label="room temperature")
plt.xlabel("hours after death"); plt.ylabel(r"$T$ ($^\circ$C)"); plt.legend()
plt.show()
