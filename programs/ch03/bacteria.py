# نمو بكتيري أسي من قياسين: N(1) = 1000 و N(4) = 3000
import numpy as np

t1, N1, t2, N2 = 1.0, 1000.0, 4.0, 3000.0
k = np.log(N2 / N1) / (t2 - t1)          # معدل النمو لكل ساعة
N0 = N1 * np.exp(-k * t1)                # العدد الابتدائي
Td = np.log(2) / k                       # زمن التضاعف
print(f"k  = {k:.4f} per hour")
print(f"N0 = {N0:.1f} cells")
print(f"doubling time = {Td:.3f} h = {60*Td:.1f} min")
t10k = np.log(10000 / N0) / k
print(f"N = 10000 at t = {t10k:.2f} h")
