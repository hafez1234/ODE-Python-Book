# حساب مشتقة دالة ليابونوف على المسارات رمزياً:  dV/dt = grad(V) . f
import sympy as sp

x, y = sp.symbols("x y", real=True)
def Vdot(V, f, vars):
    return sp.simplify(sum(sp.diff(V, v) * fi for v, fi in zip(vars, f)))

# (1) مثال يفشل فيه التقريب الخطي
f1 = [-x - 2 * y**2, x * y - y**3]
print("example 1: J(0,0) eigenvalues:", sp.Matrix(f1).jacobian([x, y]).subs({x: 0, y: 0}).eigenvals())
print("           dV/dt =", Vdot(x**2 + 2 * y**2, f1, [x, y]))

# (2) البندول المخمد: الطاقة دالة ليابونوف
th, w = sp.symbols("theta omega", real=True)
E = w**2 / 2 + 1 - sp.cos(th)
print("pendulum:  dE/dt =", Vdot(E, [w, -sp.sin(th) - w / 2], [th, w]))

# (3) SIR مع الولادات والوفيات (N = 1): الاتزان المتوطن ودالة كوروبينيكوف-ويك
S, I, b, g, m = sp.symbols("S I beta gamma mu", positive=True)
fS, fI = m - b * S * I - m * S, b * S * I - (g + m) * I
Ss, Is = (g + m) / b, m * (b - g - m) / (b * (g + m))
print("endemic equilibrium check:", sp.simplify(fS.subs({S: Ss, I: Is})), sp.simplify(fI.subs({S: Ss, I: Is})))
V = S - Ss * sp.log(S) + I - Is * sp.log(I)
claim = -(m + b * Is) * (S - Ss)**2 / S
print("SIR: dV/dt - claim =", sp.simplify(Vdot(V, [fS, fI], [S, I]) - claim))
