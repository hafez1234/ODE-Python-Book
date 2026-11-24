# نموذج أكرمان للجلوكوز: g'' + 2a g' + w0^2 g = 0 لمريضين
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 8, 800)
# قيم m_i افتراضية للتوضيح؛ البيانات تحدد alpha و omega0 فقط
g0, m1, m2, m3 = 100.0, 0.6, 1.0, 1.0            # g0: زيادة الجلوكوز فوق مستوى الصيام (mg/dL)
for name, m4, style in [("patient A", 3.0, "-"), ("patient B", 1.0, "--")]:
    a = (m1 + m3) / 2
    w0 = np.sqrt(m1 * m3 + m2 * m4)
    w = np.sqrt(w0**2 - a**2)
    c2 = (-m1 * g0 + a * g0) / w                  # من g'(0) = -m1 g0
    g = np.exp(-a * t) * (g0 * np.cos(w * t) + c2 * np.sin(w * t))
    T0 = 2 * np.pi / w0
    print(f"{name}: omega0 = {w0:.3f} 1/h,  T0 = {T0:.2f} h  ->  "
          f"{'normal' if T0 < 4 else 'suspect diabetes'},  lowest g = {g.min():.1f}")
    plt.plot(t, 90 + g, style, label=rf"{name}: $T_0={T0:.2f}$ h")
plt.axhline(90, color="gray", lw=1, ls=":")
plt.xlabel("$t$ (h)"); plt.ylabel("blood glucose (mg/dL)"); plt.legend()
plt.show()
