"""
Compare NEURON vs Jaxley Results
"""

import numpy as np
import matplotlib.pyplot as plt

print("="*60)
print("COMPARING NEURON vs JAXLEY")
print("="*60)

# Load results
neuron_data = np.load('neuron_results.npz')
jaxley_data = np.load('jaxley_results.npz')

t_neuron = neuron_data['time']
v_neuron = neuron_data['voltage']

t_jaxley = jaxley_data['time']
v_jaxley = jaxley_data['voltage']

print(f"\nNEURON: {len(t_neuron)} timepoints")
print(f"Jaxley: {len(t_jaxley)} timepoints")

# Interpolate NEURON to Jaxley timepoints for comparison
v_neuron_interp = np.interp(t_jaxley, t_neuron, v_neuron)

# Calculate differences
diff = v_jaxley - v_neuron_interp
rmse = np.sqrt(np.mean(diff**2))
max_diff = np.max(np.abs(diff))

print(f"\n{'='*60}")
print(f"COMPARISON METRICS")
print(f"{'='*60}")
print(f"RMSE:           {rmse:.6f} mV")
print(f"Max difference: {max_diff:.6f} mV")
print(f"Mean NEURON:    {v_neuron.mean():.4f} mV")
print(f"Mean Jaxley:    {v_jaxley.mean():.4f} mV")
print(f"{'='*60}")

# Plot comparison
fig, axes = plt.subplots(3, 1, figsize=(12, 10))

# Overlay both traces
axes[0].plot(t_neuron, v_neuron, 'b-', linewidth=2, label='NEURON', alpha=0.7)
axes[0].plot(t_jaxley, v_jaxley, 'g--', linewidth=2, label='Jaxley', alpha=0.7)
axes[0].set_ylabel('Voltage (mV)', fontsize=12)
axes[0].set_title('NEURON vs Jaxley Comparison', fontsize=14, fontweight='bold')
axes[0].legend(fontsize=12)
axes[0].grid(True, alpha=0.3)

# Zoom in during stimulus
axes[1].plot(t_neuron, v_neuron, 'b-', linewidth=2, label='NEURON', alpha=0.7)
axes[1].plot(t_jaxley, v_jaxley, 'g--', linewidth=2, label='Jaxley', alpha=0.7)
axes[1].set_xlim(90, 650)
axes[1].set_ylabel('Voltage (mV)', fontsize=12)
axes[1].set_title('Zoomed View (Stimulus Period)', fontsize=12)
axes[1].legend(fontsize=10)
axes[1].grid(True, alpha=0.3)

# Difference plot
axes[2].plot(t_jaxley, diff, 'r-', linewidth=1.5)
axes[2].set_xlabel('Time (ms)', fontsize=12)
axes[2].set_ylabel('Difference (mV)', fontsize=12)
axes[2].set_title(f'Jaxley - NEURON (RMSE: {rmse:.6f} mV)', fontsize=12)
axes[2].axhline(0, color='k', linestyle='--', alpha=0.3)
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('comparison.png', dpi=150)
print("\n✓ Comparison plot saved: comparison.png")

# Success criteria
print("\n" + "="*60)
if rmse < 0.01:
    print("✓ EXCELLENT MATCH! (RMSE < 0.01 mV)")
elif rmse < 0.1:
    print("✓ VERY GOOD MATCH! (RMSE < 0.1 mV)")
elif rmse < 1.0:
    print("✓ GOOD MATCH! (RMSE < 1.0 mV)")
else:
    print("⚠ LARGE DIFFERENCE - check parameters!")
print("="*60)
