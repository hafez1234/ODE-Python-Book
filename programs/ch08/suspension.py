# ممتص الصدمات: أي تخميد يعيد الهيكل المعلّق أسرع دون تذبذب؟
import numpy as np
import matplotlib.pyplot as plt

m, k = 250.0, 16000.0                  # الهيكل المعلّق فوق عجلة: كغ ، نيوتن/م
c_cr = 2 * np.sqrt(m * k)
print(f"critical damping c_cr = {c_cr:.0f} N s/m")

t = np.linspace(0, 2.5, 1000)
x0 = 0.05                              # إزاحة ابتدائية 5 سم بعد المطب
for f in [0.3, 1.0, 2.0]:
    c = f * c_cr
    lam, w0 = c / (2 * m), np.sqrt(k / m)
    if f < 1:
        wd = np.sqrt(w0**2 - lam**2)
        x = x0 * np.exp(-lam * t) * (np.cos(wd * t) + lam / wd * np.sin(wd * t))
    elif f == 1:
        x = x0 * (1 + lam * t) * np.exp(-lam * t)
    else:
        r1, r2 = -lam + np.sqrt(lam**2 - w0**2), -lam - np.sqrt(lam**2 - w0**2)
        x = x0 * (r2 * np.exp(r1 * t) - r1 * np.exp(r2 * t)) / (r2 - r1)
    ts = t[np.nonzero(np.abs(x) > 0.02 * x0)[0][-1]]          # زمن الاستقرار 2%
    print(f"c = {f:3.1f} c_cr:  settling time (2%) = {ts:.3f} s")
    plt.plot(t, 100 * x, label=rf"$c={f}\,c_{{cr}}$")
plt.axhline(0, color="k", lw=0.6)
plt.xlabel("$t$ (s)"); plt.ylabel("$x$ (cm)"); plt.legend()
plt.show()
