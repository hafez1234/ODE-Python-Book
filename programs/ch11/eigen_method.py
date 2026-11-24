# طريقة القيم الذاتية: x' = A x  وحلها x = sum c_i v_i e^{lambda_i t}
import numpy as np
from scipy.linalg import expm

A = np.array([[1.0, 2.0], [3.0, 2.0]])
lam, V = np.linalg.eig(A)                    # الأعمدة هي المتجهات الذاتية (بطول 1)
lam, V = np.real_if_close(lam), np.real_if_close(V)   # يحذف الجزء التخيلي إن كان صفراً
print("eigenvalues:", lam)
print("eigenvectors scaled:", [np.round(V[:, i] / V[0, i], 4) for i in range(2)])

x0 = np.array([1.0, 0.0])
c = np.linalg.solve(V, x0)                    # الثوابت من الشرط الابتدائي
t = 0.7
x_eig = V @ (c * np.exp(lam * t))
x_expm = expm(A * t) @ x0                     # الحل بالأس المصفوفي
print("x(0.7) eigen :", x_eig)
print("x(0.7) expm  :", x_expm)

for M in ([[-1, -2], [2, -1]], [[3, -1], [1, 1]]):
    mu = np.real_if_close(np.linalg.eigvals(M))
    print(np.array(M).tolist(), "-> eigenvalues", np.round(mu, 6))
