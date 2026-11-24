# التمرين 0.8: رسم sin t و exp(-0.2t) sin t و exp(-0.2t) على [0, 6pi]
# الدالة الثانية تمثل اهتزازاً مخمداً (نابض أو بندول مع احتكاك)، والثالثة غلافها
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
t = np.linspace(0, 6 * np.pi, 600)
plt.plot(t, np.sin(t), label=r"$\sin t$")
plt.plot(t, np.exp(-0.2 * t) * np.sin(t), label=r"$e^{-0.2t}\sin t$")
plt.plot(t, np.exp(-0.2 * t), "k--", label=r"$e^{-0.2t}$")
plt.title("Undamped vs damped oscillation")
plt.xlabel("$t$"); plt.legend()
plt.savefig(os.path.join(HERE, "ex8.png"), dpi=120)
print("saved ex8.png")
