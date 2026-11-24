# الفصل 3، التمرين 20: جرعة تحميل D_L تجعل القمة الأولى تساوي القمة المستقرة
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
D, V, T_half, tau = 300.0, 40.0, 6.0, 8.0
k = np.log(2) / T_half
r = np.exp(-k * tau)
C0 = D / V
DL = D / (1 - r)                   # القمة الأولى DL/V = C0/(1-r)
print(f"loading dose D_L = D/(1-r) = {DL:.1f} mg")

def conc(t, first_dose, n=10):
    C = np.zeros_like(t)
    for j in range(n):
        dose = first_dose if j == 0 else D
        C += np.where(t >= j * tau, dose / V * np.exp(-k * (t - j * tau)), 0.0)
    return C

t = np.linspace(0, 80, 4000)
for name, d0 in [("no loading dose", D), ("with loading dose", DL)]:
    C = conc(t, d0)
    print(f"{name:18s}: min over [0.1, 80] h = {C[t > 0.1].min():.2f}, max = {C.max():.2f} mg/L")
    plt.plot(t, C, label=name)
plt.fill_between(t, 4, 15, color="g", alpha=0.1, label="window")
plt.xlabel("t (h)"); plt.ylabel("C (mg/L)"); plt.legend()
plt.savefig(os.path.join(HERE, "ex20.png"), dpi=120)
