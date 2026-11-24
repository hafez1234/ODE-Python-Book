# الفصل 5، التمرين 18: حلا آيري عددياً والرونسكيان ثابت (صيغة آبل مع p = 0)
import numpy as np
from scipy.integrate import solve_ivp

rhs = lambda x, z: [z[1], x * z[0]]
xs = np.array([-8, -4, -1, 0, 1, 2, 3])
kw = dict(rtol=1e-11, atol=1e-13, dense_output=True)
sols = []
for z0 in ([1.0, 0.0], [0.0, 1.0]):
    left = solve_ivp(rhs, [0, -8], z0, **kw)
    right = solve_ivp(rhs, [0, 3], z0, **kw)
    sols.append((left, right))

def value(pair, x):
    left, right = pair
    return left.sol(x) if x < 0 else right.sol(x)

for xv in xs:
    y1, y1p = value(sols[0], xv)
    y2, y2p = value(sols[1], xv)
    print(f"x = {xv:3d}:  W = y1 y2' - y1' y2 = {y1*y2p - y1p*y2:.10f}")
