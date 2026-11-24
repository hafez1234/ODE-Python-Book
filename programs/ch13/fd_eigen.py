# القيم الذاتية بالفروق المنتهية:  -y'' = lambda y ,  y(0) = y(1) = 0
import numpy as np

for N in [10, 20, 40, 80]:
    h = 1 / N
    A = (np.diag(2 * np.ones(N - 1)) - np.diag(np.ones(N - 2), 1) - np.diag(np.ones(N - 2), -1)) / h**2
    lam = np.sort(np.linalg.eigvalsh(A))[:3]
    print(f"N = {N:3d}: " + "  ".join(f"{v:9.4f}" for v in lam))
print("exact  : " + "  ".join(f"{(n * np.pi)**2:9.4f}" for n in (1, 2, 3)))
