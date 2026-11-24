# الفصل 11، التمرين 20: مقارنة P e^{Dt} P^{-1} بالدالة expm
# لمصفوفة عشوائية ثم للمصفوفة الناقصة [[3, -1], [1, 1]]
import numpy as np
from scipy.linalg import expm

def via_eig(A, t):
    lam, P = np.linalg.eig(A)
    lam, P = np.real_if_close(lam), np.real_if_close(P)   # يحذف الجزء التخيلي إن كان صفراً
    return (P @ np.diag(np.exp(lam * t)) @ np.linalg.inv(P)).real, P

rng = np.random.default_rng(1)
A = rng.normal(size=(3, 3))
E1, P = via_eig(A, 1.0)
print("random matrix: max |P e^{Dt} P^-1 - expm| =", f"{np.max(np.abs(E1 - expm(A))):.2e}")
print("               cond(P) =", f"{np.linalg.cond(P):.2e}")

B = np.array([[3.0, -1.0], [1.0, 1.0]])
E2, P = via_eig(B, 1.0)
exact = np.exp(2.0) * np.array([[2.0, -1.0], [1.0, 0.0]])   # e^{2t}(I + (B-2I)t) at t = 1
print("defective matrix: eigenvalues", np.real_if_close(np.linalg.eigvals(B)))
print("                  det(P) =", f"{np.linalg.det(P):.2e}", " cond(P) =", f"{np.linalg.cond(P):.2e}")
print("                  max |P e^{Dt} P^-1 - expm| =", f"{np.max(np.abs(E2 - expm(B))):.2e}")
print("                  max |expm - exact|       =", f"{np.max(np.abs(expm(B) - exact)):.2e}")
# الخلاصة: المصفوفة الناقصة لا تقبل التقطير؛ P شبه منفردة فتفقد الطريقة
# نحو نصف الخانات، بينما expm تبقى دقيقة
