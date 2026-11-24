# دائرة RLC: الاستجابة لجهد ثابت ، ومنحنى التوليف لجهد متردد
import numpy as np
import matplotlib.pyplot as plt

L, R, C, E0 = 1.0, 20.0, 0.002, 100.0
t = np.linspace(0, 0.6, 6001)                              # شبكة دقيقة لتحديد زمن القمة
i = 5 * np.exp(-10 * t) * np.sin(20 * t)                   # التيار من المثال
print(f"max current = {i.max():.3f} A at t = {t[i.argmax()]:.4f} s")

w = np.linspace(1, 60, 1000)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.3))
a1.plot(t, i); a1.set_xlabel("$t$ (s)"); a1.set_ylabel("$i$ (A)")
for R_ in [5, 10, 20, 40]:
    I = E0 / np.sqrt(R_**2 + (L * w - 1 / (C * w))**2)   # سعة التيار = E0 / Z
    a2.plot(w, I, label=rf"$R={R_}\,\Omega$")
a2.axvline(1 / np.sqrt(L * C), ls=":", color="gray")
a2.set_xlabel(r"$\omega$ (rad/s)"); a2.set_ylabel("current amplitude (A)"); a2.legend(fontsize=9)
print(f"resonance omega = 1/sqrt(LC) = {1/np.sqrt(L*C):.3f} rad/s")

# توليف مذياع على محطة 1 ميغاهيرتز بملف 250 ميكروهنري
Lr, f = 250e-6, 1e6
print(f"radio: C = {1 / (Lr * (2*np.pi*f)**2) * 1e12:.1f} pF")
plt.tight_layout(); plt.show()
