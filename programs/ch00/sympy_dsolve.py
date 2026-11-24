# أول معادلة تفاضلية نحلها بالحاسوب: y' = -2y مع y(0) = 3
import sympy as sp

t = sp.symbols('t')
y = sp.Function('y')

ode = sp.Eq(y(t).diff(t), -2 * y(t))
general = sp.dsolve(ode)                         # الحل العام
particular = sp.dsolve(ode, ics={y(0): 3})       # الحل الخاص
print("general   :", general)
print("particular:", particular)
print("check     :", sp.checkodesol(ode, particular))   # التحقق من صحة الحل
