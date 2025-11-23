import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress

N = np.array([20, 35, 50, 75, 100])

# E = 5.0 Data
tau_5 = np.array([13400, 25100, 79500, 92000, 135500])

# E = 2.0 Data
tau_2 = np.array([32500, 99000, 184500, 275500, 362500])

log_N = np.log(N)

# Fit for E=5
slope5, int5, r5, p5, err5 = linregress(log_N, np.log(tau_5))
fit_tau_5 = np.exp(int5) * N**slope5

# Fit for E=2
slope2, int2, r2, p2, err2 = linregress(log_N, np.log(tau_2))
fit_tau_2 = np.exp(int2) * N**slope2

# ==========================================
# PLOT
# ==========================================
plt.figure(figsize=(9, 7))

# --- Plot E=2 (Weak Field) ---
plt.scatter(N, tau_2, color='blue', s=100, marker='s', label='Weak Field ($E=2.0$)')
plt.plot(N, fit_tau_2, color='blue', linestyle='--', linewidth=2, 
         label=f'Fit: $\\alpha={slope2:.2f}$')

# --- Plot E=5 (Strong Field) ---
plt.scatter(N, tau_5, color='red', s=100, marker='o', label='Strong Field ($E=5.0$)')
plt.plot(N, fit_tau_5, color='red', linestyle='--', linewidth=2, 
         label=f'Fit: $\\alpha={slope5:.2f}$')

# --- Settings ---
plt.xscale('log')
plt.yscale('log')

plt.xlabel('Polymer Length ($N$)', fontsize=14)
plt.ylabel(r'Translocation Time ($\tau$)', fontsize=14)
plt.title('Universal Scaling Law', fontsize=16)

plt.grid(True, which="both", ls="-", alpha=0.2)
plt.legend(fontsize=12, loc='upper left')

plt.tight_layout()
plt.savefig('scaling_loglog.png', dpi=300)
plt.show()

print(f"Exponent E=5: {slope5:.3f}")
print(f"Exponent E=2: {slope2:.3f}")