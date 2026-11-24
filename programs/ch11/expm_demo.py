# الأس المصفوفي e^{At} رمزياً وعددياً ، والحل المستقر لنظام بمدخل ثابت
import numpy as np
import sympy as sp

t = sp.symbols('t', real=True)
for M in ([[0, 1], [-1, 0]], [[3, -1], [1, 1]]):
    E = sp.simplify((sp.Matrix(M) * t).exp())
    print(f"A = {M}:  e^(At) =", E.tolist())

# خزانا الفصل 7:  x' = A x + b  والاتزان x* = -A^{-1} b
A = np.array([[-0.08, 0.02], [0.08, -0.08]]); b = np.array([1.2, 0.0])
print("eigenvalues:", np.real_if_close(np.linalg.eigvals(A)))
print("equilibrium x* =", -np.linalg.solve(A, b))
