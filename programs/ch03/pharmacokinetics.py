# الحركية الدوائية: جرعات متكررة لدواء عمر نصفه 6 ساعات
import numpy as np
import matplotlib.pyplot as plt

D, V, T_half, tau = 300.0, 40.0, 6.0, 8.0     # ملغ، لتر، ساعة، ساعة
k = np.log(2) / T_half
C0 = D / V

def concentration(t, n_doses=10):
    C = np.zeros_like(t)
    for n in range(n_doses):                   # مبدأ التراكب: نجمع أثر كل جرعة
        tn = n * tau
        C += np.where(t >= tn, C0 * np.exp(-k * (t - tn)), 0.0)
    return C

r = np.exp(-k * tau)
print(f"k = {k:.4f} 1/h, C0 = {C0:.2f} mg/L")
print(f"steady-state peak   = {C0 / (1 - r):.2f} mg/L")
print(f"steady-state trough = {C0 * r / (1 - r):.2f} mg/L")

t = np.linspace(0, 80, 2000)
plt.fill_between(t, 4, 15, color="C2", alpha=0.12, label="therapeutic window")
plt.plot(t, concentration(t), label="repeated doses every 8 h")
plt.axhline(C0 / (1 - r), color="C3", ls=":", lw=1.2)
plt.axhline(C0 * r / (1 - r), color="C3", ls=":", lw=1.2)
plt.xlabel("$t$ (h)"); plt.ylabel("$C$ (mg/L)"); plt.legend(loc="lower right")
plt.show()
