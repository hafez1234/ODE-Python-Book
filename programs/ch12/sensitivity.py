# مؤشرات الحساسية: لـ R0 = beta / (gamma + mu) رمزياً، ولقمة الوباء في SIR عددياً
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

b, g, m = sp.symbols('beta gamma mu', positive=True)
R0 = b / (g + m)
vals = {b: 0.5, g: 0.2, m: 1 / (70 * 365)}                     # لكل يوم
idx = {}
for p in (b, g, m):
    idx[str(p)] = float((sp.diff(R0, p) * p / R0).subs(vals))  # (dR0/dp)(p/R0)
    print(f"index of R0 w.r.t. {str(p):5s} = {idx[str(p)]:+.5f}")

def peak(beta, gamma):                                          # I عند القمة (حين I' = 0)
    rhs = lambda t, z: [-beta * z[0] * z[1], beta * z[0] * z[1] - gamma * z[1]]
    top = lambda t, z: beta * z[0] - gamma
    top.terminal = True
    s = solve_ivp(rhs, [0, 500], [1 - 1e-6, 1e-6], events=top, rtol=1e-11, atol=1e-14)
    return s.y_events[0][0][1]

beta, gamma, eps = 0.5, 0.2, 1e-4
P0 = peak(beta, gamma)
Sb = (peak(beta * (1 + eps), gamma) - peak(beta * (1 - eps), gamma)) / (2 * eps * P0)
Sg = (peak(beta, gamma * (1 + eps)) - peak(beta, gamma * (1 - eps))) / (2 * eps * P0)
R = beta / gamma
print(f"peak I/N = {P0:.4f};  indices: beta {Sb:+.3f}, gamma {Sg:+.3f}")
print(f"formula ln(R0) / (R0 * Imax) = {np.log(R) / (R * P0):.3f}")

plt.bar(["$R_0$: β", "$R_0$: γ", "$R_0$: μ", "peak: β", "peak: γ"],
        [idx["beta"], idx["gamma"], idx["mu"], Sb, Sg],
        color=["C0", "C0", "C0", "C3", "C3"])
plt.axhline(0, color="k", lw=0.8); plt.ylabel("sensitivity index")
plt.show()
