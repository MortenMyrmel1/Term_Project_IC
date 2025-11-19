import numpy as np
import matplotlib.pyplot as plt

file_0C = "Simulation_data/linear_i_in_vs_i_out_0_grader"
file_27C = "Simulation_data/linear_i_in_vs_i_out_27grader"
file_50C = "Simulation_data/linear_i_in_vs_i_out_50_grader"

def load_data(path):
    data = np.loadtxt(path, skiprows=1)
    return data[:, 0] * 1e6, data[:, 1] * 1e6  

iin_0C,  iout_0C  = load_data(file_0C)
iin_27C, iout_27C = load_data(file_27C)
iin_50C, iout_50C = load_data(file_50C)

plt.figure(figsize=(8,6))

plt.plot(iin_27C, iout_27C, linewidth=2.5, label="TT, 27°C")

plt.plot(iin_0C,  iout_0C,  linewidth=1.2, linestyle="--", alpha=0.8, label="TT, 0°C")
plt.plot(iin_50C, iout_50C, linewidth=1.2, linestyle="--", alpha=0.8, label="TT, 50°C")

plt.xlabel("$I_{in}$ [$\\mu$A]")
plt.ylabel("$I_{out}$ [$\\mu$A]")

plt.title("$I_{out}$ [$\\mu$A] vs. $I_{in}$ [$\\mu$A] , TT Corner")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()