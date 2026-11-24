# دالة تحسب درجة حرارة جسم يبرد (قانون نيوتن للتبريد)
import math

def temperature(t, T0=90.0, Ta=25.0, k=0.08):
    """T(t) = Ta + (T0 - Ta) * exp(-k t)"""
    return Ta + (T0 - Ta) * math.exp(-k * t)

for t in [0, 5, 10, 20, 40]:
    print(f"t = {t:2d} min   T = {temperature(t):6.2f} C")

# دالة مجهولة الاسم (lambda) لنفس الغرض بثابت تبريد أكبر
fast = lambda t: temperature(t, k=0.2)
print("after 10 min (k=0.2):", round(fast(10), 2))
