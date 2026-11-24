# بايثون كآلة حاسبة علمية: عمر النصف للكربون-14
import math

T_half = 5730                   # عمر النصف بالسنوات
k = math.log(2) / T_half        # ثابت الاضمحلال
print("k =", k)

t = 1000                        # بعد ألف سنة
fraction = math.exp(-k * t)     # النسبة المتبقية
print("remaining fraction =", fraction)
print("remaining percent  =", round(100 * fraction, 2), "%")

print(7 / 2, 7 // 2, 7 % 2, 2 ** 10)   # قسمة، قسمة صحيحة، باقي، أس
