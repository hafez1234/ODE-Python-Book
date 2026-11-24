# التأريخ بالكربون-14: عظمة تحتوي 18% من الكربون-14 الأصلي
import numpy as np
import matplotlib.pyplot as plt

T_half = 5730.0
k = np.log(2) / T_half
fraction = 0.18
age = -np.log(fraction) / k
print(f"k   = {k:.6e} per year")
print(f"age = {age:.0f} years")

t = np.linspace(0, 40000, 400)
plt.plot(t, 100 * np.exp(-k * t))
for n in range(1, 6):                    # علامات أعمار النصف المتتالية
    plt.plot(n * T_half, 100 / 2**n, "o", color="C1")
plt.axhline(18, color="C3", ls=":"); plt.axvline(age, color="C3", ls=":")
plt.annotate(f"{age:.0f} years", (age, 18), (age + 2500, 40),
             arrowprops=dict(arrowstyle="->", color="C3"), color="C3")
plt.xlabel("$t$ (years)"); plt.ylabel("C-14 remaining (%)")
plt.show()
