# التمرين 9.27: تعامد J0(j_m r) على [0, 1] مع الوزن r ، وفشله دون الوزن
import numpy as np
from scipy.integrate import quad
from scipy.special import jv, jn_zeros

j = jn_zeros(0, 4)
G = np.zeros((4, 4)); G0 = np.zeros((4, 4))
for m in range(4):
    for n in range(4):
        G[m, n] = quad(lambda r: r * jv(0, j[m] * r) * jv(0, j[n] * r), 0, 1)[0]
        G0[m, n] = quad(lambda r: jv(0, j[m] * r) * jv(0, j[n] * r), 0, 1)[0]
np.set_printoptions(precision=6, suppress=True)
print("with weight r:\n", G)
print("predicted diagonal J1(j_n)^2 / 2:", 0.5 * jv(1, j)**2)
print("max off-diagonal (weight r):", np.abs(G - np.diag(np.diag(G))).max())
print("without weight:\n", G0)
print("max off-diagonal (no weight):", np.abs(G0 - np.diag(np.diag(G0))).max())
