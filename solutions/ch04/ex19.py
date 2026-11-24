# الفصل 4، التمرين 19: دالة phase_line(f, a, b) تجد نقاط الاتزان وتصنّفها آلياً
import numpy as np
from scipy.optimize import brentq, minimize_scalar

def phase_line(f, a, b, n=20001, tol=1e-7):
    ys = np.linspace(a, b, n)
    fs = f(ys)
    roots = []
    for i in range(n - 1):
        if fs[i] == 0:
            roots.append(ys[i])
        elif fs[i] * fs[i + 1] < 0:
            roots.append(brentq(f, ys[i], ys[i + 1]))
    # جذور مكررة لا تغيّر الإشارة: نبحث عن قيم صغرى محلية لـ |f| قريبة من الصفر
    af = np.abs(fs)
    for i in range(1, n - 1):
        if af[i] <= af[i - 1] and af[i] <= af[i + 1] and af[i] < 1e-6 and fs[i-1] * fs[i+1] > 0:
            m = minimize_scalar(lambda y: abs(f(y)), bounds=(ys[i-1], ys[i+1]),
                                method="bounded", options={"xatol": 1e-10})
            roots.append(m.x)
    roots = sorted(set(np.round(roots, 6)))
    out = []
    for r in roots:
        left, right = f(r - 1e-3), f(r + 1e-3)
        if left > 0 and right < 0:
            kind = "stable"
        elif left < 0 and right > 0:
            kind = "unstable"
        else:
            kind = "semi-stable"
        out.append((r, kind))
    return out

tests = {
    "(a) y^2 - 4":          (lambda y: y**2 - 4, -5, 5),
    "(b) y(2 - y)":         (lambda y: y * (2 - y), -1, 3),
    "(c) y^3 - y":          (lambda y: y**3 - y, -2, 2),
    "(d) (y-2)^2 (y+1)":    (lambda y: (y - 2)**2 * (y + 1), -3, 4),
    "(e) sin y":            (lambda y: np.sin(y), -7, 7),
}
for name, (f, a, b) in tests.items():
    res = ", ".join(f"{r:+.4f} {k}" for r, k in phase_line(f, a, b))
    print(f"{name:20s}: {res}")
