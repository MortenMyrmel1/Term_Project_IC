import numpy as np
import matplotlib.pyplot as plt

file_tt = r"Simulation_data/TTcorner_27grader_sweep_7v"
file_ss = r"Simulation_data/SScorner_27grader_sweep_7v"

def load_data(path):
    data = np.loadtxt(path, skiprows=1)
    vout = data[:, 0]          
    iout = data[:, 1] * 1e6    
    return vout, iout

v_tt, i_tt = load_data(file_tt)
v_ss, i_ss = load_data(file_ss)

plt.figure(figsize=(8, 5))

plt.plot(v_tt, i_tt, label="TT, 27°C", linewidth=2)
plt.plot(v_ss, i_ss, label="SS, 27°C", linestyle="--", linewidth=2)

Vout_min = 0.4
plt.axvline(Vout_min, color="red", linestyle=":", linewidth=2,
            label=r"$V_{out,min} \approx 0.4 V$")

plt.xlabel(r"$V_{out}$ [V]", fontsize=12)
plt.ylabel(r"$I_{out}$ [$\mu$A]", fontsize=12)
plt.title(r"$I_{out}$ vs. $V_{out}$ for TT and SS Corner ($I_{in}=45\,\mu A$)",
          fontsize=13)

plt.grid(True, alpha=0.3)
plt.legend(loc="lower right", fontsize=11)
plt.xlim(0, 3)   
plt.tight_layout()
plt.show()