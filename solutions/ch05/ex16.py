# الفصل 5، التمرين 16: رونسكيان {1, cos x, cos 2x, cos^2 x}
import sympy as sp

x = sp.symbols('x')
fs = [sp.Integer(1), sp.cos(x), sp.cos(2 * x), sp.cos(x)**2]
W = sp.simplify(sp.wronskian(fs, x))
print("W =", W)
# التفسير: cos^2 x = (1 + cos 2x)/2 فالدوال مرتبطة خطياً
print("check identity:", sp.simplify(fs[3] - (fs[0] + fs[2]) / 2))
