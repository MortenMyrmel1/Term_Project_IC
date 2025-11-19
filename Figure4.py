import matplotlib.pyplot as plt
import numpy as np
import os

folder = r"C:\Users\morte\Documents\IC_project_simulations\Simulation_data"

files = [
    "tt_0_grad",
    "ff_0_grad",
    "ss_0_grad",
    "tt_27_grad",
    "ff_27_grad",
    "ss_27_grad",
    "tt_50_grad",
    "ff_50_grad",
    "ss_50_grad",
]

colors = {"tt": "red", "ff": "green", "ss": "blue"}
linestyles = {"0": "-", "27": "--", "50": ":"}

plt.figure(figsize=(10, 6))

for fname in files:
    filepath = os.path.join(folder, fname)

    data = np.loadtxt(filepath, skiprows=1)
    x = data[:, 0]            
    y = data[:, 1] * 1e6      

    parts = fname.split("_")
    corner = parts[0]
    temp = parts[1]

    color = colors[corner]
    linestyle = linestyles[temp]
    label = f"{corner.upper()} with {temp}°C"

    plt.plot(x, y, label=label, color=color, linestyle=linestyle, linewidth=2)

plt.xlabel("$V_{out}$ [V]")
plt.ylabel("$I_{out}$ [µA]")
plt.title("DC Output Sweep of the Wide-Swing Current Mirror\n($I_{in} = 45\\,\\mu$A)")

plt.xlim(0, 0.42)
plt.grid(True, alpha=0.4)
plt.legend()
plt.tight_layout()
plt.show()