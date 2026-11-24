# الإنتروبيا كعامل تكامل: dq = Cv dT + (R T / V) dV لمول من غاز مثالي
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

T, V, Cv, R = sp.symbols('T V C_v R', positive=True)
M, N = Cv, R * T / V
print("dq exact?     ", sp.simplify(sp.diff(M, V) - sp.diff(N, T)) == 0)
M2, N2 = M / T, N / T                            # نضرب في عامل التكامل 1/T
print("dq/T exact?   ", sp.simplify(sp.diff(M2, V) - sp.diff(N2, T)) == 0)
S = sp.integrate(M2, T) + sp.integrate(sp.simplify(N2 - sp.diff(sp.integrate(M2, T), V)), V)
print("entropy S =", S)

# منحنيات ثبات الإنتروبيا (أديباتية) ومنحنيات ثبات الحرارة في المستوى P-V
Rv, Cvv = 8.314, 1.5 * 8.314                     # غاز أحادي الذرة
Vs = np.linspace(0.01, 0.06, 200)                # m^3
for T0 in [300, 450, 600]:
    plt.plot(Vs * 1e3, Rv * T0 / Vs / 1e3, color="C0", lw=1.4)
for c in [300 * 0.02**(Rv/Cvv), 600 * 0.02**(Rv/Cvv)]:
    Tad = c / Vs**(Rv / Cvv)                     # T V^(R/Cv) = const
    plt.plot(Vs * 1e3, Rv * Tad / Vs / 1e3, color="C1", lw=2)
plt.plot([], [], color="C0", label="isotherms  $T$ = const")
plt.plot([], [], color="C1", lw=2, label="adiabats  $S$ = const")
plt.xlabel("$V$ (L)"); plt.ylabel("$P$ (kPa)"); plt.legend()
plt.show()
