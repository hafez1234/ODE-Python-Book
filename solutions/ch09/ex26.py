# التمرين 9.26: أول ثلاثة جذور لـ J0 بطريقة نيوتن مستخدمين المتسلسلة وحدها
from math import factorial
from scipy.special import jn_zeros

M = 40                                    # عدد حدود المتسلسلة
J0 = lambda x: sum((-1)**m / factorial(m)**2 * (x / 2)**(2 * m) for m in range(M))
# J0' = -J1 من اشتقاق المتسلسلة حداً حداً
dJ0 = lambda x: sum((-1)**m * 2 * m / factorial(m)**2 * (x / 2)**(2 * m - 1) / 2 for m in range(1, M))

roots = []
for x in [2.0, 5.5, 8.5]:                 # تخمينات أولية من الرسم
    for _ in range(30):
        step = J0(x) / dJ0(x)
        x -= step
        if abs(step) < 1e-14:
            break
    roots.append(x)
ref = jn_zeros(0, 3)
for r, z in zip(roots, ref):
    print(f"Newton: {r:.12f}   jn_zeros: {z:.12f}   diff = {abs(r - z):.1e}")
