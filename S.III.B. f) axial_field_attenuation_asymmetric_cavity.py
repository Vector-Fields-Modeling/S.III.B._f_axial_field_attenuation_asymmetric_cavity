import numpy as np
import matplotlib.pyplot as plt

# Design parameters (Chapter 5, Section 5.1)
r_ori = 0.2154e-3   # Capillary aperture radius (m)
E_peak = 5.0e11     # Peak focal electric field (V/m)

# Axial domain inside cavity (dipole approximation valid for x > r_ori up to a = 10.0 mm)
x_mm = np.linspace(0.25, 10.0, 1000)
x_m = x_mm * 1e-3

# Eq. (S. III. 48): Inverse-cube Bethe dipole axial decay
E_int = (r_ori**3 * E_peak) / (3 * np.pi * x_m**3)

# Key reference points: 3*r_ori (0.65 mm), 2.0 mm, and rear cavity wall (10.0 mm)
pts_x = np.array([0.65, 2.0, 10.0])
pts_E = (r_ori**3 * E_peak) / (3 * np.pi * (pts_x * 1e-3)**3)

plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(7.5, 4.8), dpi=100)

# Shaded physical zones
ax.axvspan(0.25, 0.65, color='#FDEBD0', alpha=0.6, label='Near-Aperture Fringe Zone ($x \\leq 3r_{ori}$)')
ax.axvspan(1.0, 10.0, color='#EBF5FB', alpha=0.8, label='Field-Free Drift Cavity ($x > 1.0$ mm)')
ax.axvline(1.0, color='#2E86C1', linestyle=':', linewidth=1.0)

# Main decay curve and markers
ax.semilogy(x_mm, E_int, color='#1B4F72', linewidth=2.2, label='Bethe Axial Field $E_{int}(x) \\propto x^{-3}$ (Eq. S. III. 50)')
ax.scatter(pts_x, pts_E, color='#C0392B', s=45, zorder=5)

# Callout annotations
ax.annotate('Fringe Limit ($x = 0.65$ mm)\n$E_{int} = 1.96 \\times 10^9$ V/m',
            xy=(0.65, pts_E[0]), xytext=(1.9, 3.6e9),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.0),
            fontsize=9.5, bbox=dict(boxstyle='round,pad=0.3', fc='white', ec='#2E86C1', lw=0.7))

ax.annotate('Drift Benchmark ($x = 2.0$ mm)\n$E_{int} = 6.63 \\times 10^7$ V/m',
            xy=(2.0, pts_E[1]), xytext=(3.8, 1.6e8),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.0),
            fontsize=9.5, bbox=dict(boxstyle='round,pad=0.3', fc='white', ec='#1B4F72', lw=0.7))

ax.annotate('Rear Cavity Wall ($x = 10.0$ mm)\n$E_{int} = 5.30 \\times 10^5$ V/m',
            xy=(10.0, pts_E[2]), xytext=(6.7, 5.9e6),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.0),
            fontsize=9.5, bbox=dict(boxstyle='round,pad=0.3', fc='white', ec='#1C2833', lw=0.7))

ax.set_title('AXIAL FIELD ATTENUATION INSIDE THE ASYMMETRIC ELECTRODE ($a = 10.0$ mm)', fontsize=10.5, fontweight='bold', pad=10)
ax.set_xlabel('Axial Penetration Depth $x$ Inside Cavity (mm)', fontsize=10.5)
ax.set_ylabel('Residual Electric Field $E_{int}(x)$ (V/m)', fontsize=10.5)
ax.set_xlim(0.2, 10.5)
ax.set_ylim(2e5, 3e10)
ax.grid(True, which='major', linestyle='--', linewidth=0.5, color='#BDC3C7')
ax.grid(True, which='minor', linestyle=':', linewidth=0.3, color='#E5E8E8')
ax.legend(loc='upper right', fontsize=9.5, framealpha=0.95, edgecolor='#BDC3C7')

plt.tight_layout()
plt.show()