# الحالات الثلاث للمعادلة المميزة: جذور حقيقية مختلفة، جذر مكرر، جذران مركبان
import numpy as np
import matplotlib.pyplot as plt

cases = {                                  # (a, b, c)  في  a y'' + b y' + c y = 0
    "y'' + 3y' + 2y = 0": (1, 3, 2),
    "y'' + 2y' + y = 0":  (1, 2, 1),
    "y'' + 2y' + 5y = 0": (1, 2, 5),
}
x = np.linspace(0, 6, 400)
for name, (a, b, c) in cases.items():
    r = np.roots([a, b, c])                # جذور المعادلة المميزة
    print(f"{name:20s} roots: {np.round(r, 4)}")

# الحلول بالشرطين y(0) = 1 و y'(0) = 0
# (من الحل العام لكل حالة بعد تعيين الثابتين يدوياً)
y1 = 2 * np.exp(-x) - np.exp(-2 * x)                            # جذران مختلفان
y2 = (1 + x) * np.exp(-x)                                        # جذر مكرر
y3 = np.exp(-x) * (np.cos(2 * x) + 0.5 * np.sin(2 * x))          # جذران مركبان
plt.plot(x, y1, label="distinct: $r=-1,-2$")
plt.plot(x, y2, "--", label="repeated: $r=-1,-1$")
plt.plot(x, y3, label=r"complex: $r=-1\pm 2i$")
A = np.sqrt(5) / 2                         # سعة  cos 2x + 0.5 sin 2x
print(f"envelope amplitude sqrt(5)/2 = {A:.4f}, max|y3 e^x| = {np.abs(y3 * np.exp(x)).max():.4f}")
plt.plot(x, A * np.exp(-x), ":", color="gray", lw=1.2, label=r"$\pm(\sqrt{5}/2)\,e^{-x}$")
plt.plot(x, -A * np.exp(-x), ":", color="gray", lw=1.2)
plt.axhline(0, color="k", lw=0.6)
plt.xlabel("$x$"); plt.ylabel("$y$"); plt.legend()
plt.show()
