# المصفوفات في NumPy: عمليات على كل العناصر دفعة واحدة
import numpy as np

t = np.linspace(0, 2, 5)          # خمس نقاط متساوية المسافات من 0 إلى 2
print("t      =", t)
y = 3 * np.exp(-2 * t)            # حساب الدالة عند كل النقاط
print("y      =", np.round(y, 4))
print("max y  =", y.max(), "  mean y =", round(y.mean(), 4))

a = np.array([1.0, 2.0, 3.0])
b = np.array([10, 20, 30])
print("a + b  =", a + b, "  a * b =", a * b, "  a**2 =", a ** 2)
print("dot    =", np.dot(a, b))
