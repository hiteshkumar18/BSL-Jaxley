"""
Compare Spiking NEURON vs Jaxley
"""

import numpy as np
import matplotlib.pyplot as plt

print("="*60)
print("COMPARING SPIKING: NEURON vs JAXLEY")
print("="*60)

# Load results
neuron_data = np.load('neuron_spiking.npz', allow_pickle=True)
jaxley_data = np.load('jaxley_spiking.npz', allow_pickle=True)

t_neuron = neuron_data['time']
v_neuron = neuron_data['voltage']
spikes_neuron = neuron_data['spikes']

t_jaxley = jaxley_data['time']
v_jaxley = jaxley_data['voltage']
spikes_jaxley = jaxley_data['spikes']

print(f"\nNEURON:")
print(f"  Spikes: {len(spikes_neuron)}")
if len(spikes_neuron) > 0:
    print(f"  First spike: {spikes_neuron[0]:.2f} ms")

print(f"\nJaxley:")
print(f"  Spikes: {len(spikes_jaxley)}")
if len(spikes_jaxley) > 0:
    print(f"  First spike: {spikes_jaxley[0]:.2f} ms")

# Interpolate NEURON to Jaxley timepoints
v_neuron_interp = np.interp(t_jaxley, t_neuron, v_neuron)

# Calculate differences
diff = v_jaxley - v_neuron_interp
rmse = np.sqrt(np.mean(diff**2))
max_diff = np.max(np.abs(diff))

print(f"\n{'='*60}")
print(f"COMPARISON METRICS")
print(f"{'='*60}")
print(f"RMSE:           {rmse:.3f} mV")
print(f"Max difference: {max_diff:.3f} mV")
print(f"Spike count difference: {abs(len(spikes_neuron) - len(spikes_jaxley))}")

# Spike timing comparison
if len(spikes_neuron) > 0 and len(spikes_jaxley) > 0:
    n_compare = min(len(spikes_neuron), len(spikes_jaxley), 10)
    spike_diffs = [abs(spikes_neuron[i] - spikes_jaxley[i]) for i in range(n_compare)]
    mean_spike_diff = np.mean(spike_diffs)
    print(f"Mean spike timing error (first {n_compare}): {mean_spike_diff:.3f} ms")

print(f"{'='*60}")

# Plot comparison
fig, axes = plt.subplots(4, 1, figsize=(14, 12))

# Full overlay
axes[0].plot(t_neuron, v_neuron, 'r-', linewidth=1.5, label='NEURON', alpha=0.7)
axes[0].plot(t_jaxley, v_jaxley, 'b--', linewidth=1.5, label='Jaxley', alpha=0.7)
axes[0].set_ylabel('Voltage (mV)', fontsize=12)
axes[0].set_title('Spiking Comparison: NEURON vs Jaxley', fontsize=14, fontweight='bold')
axes[0].legend(fontsize=12)
axes[0].grid(True, alpha=0.3)

# Zoom on stimulus period
axes[1].plot(t_neuron, v_neuron, 'r-', linewidth=1.5, label='NEURON', alpha=0.7)
axes[1].plot(t_jaxley, v_jaxley, 'b--', linewidth=1.5, label='Jaxley', alpha=0.7)
axes[1].set_xlim(90, 650)
axes[1].set_ylabel('Voltage (mV)', fontsize=12)
axes[1].set_title('Zoomed: Spiking Period', fontsize=12)
axes[1].legend(fontsize=10)
axes[1].grid(True, alpha=0.3)

# Zoom on single spike
if len(spikes_neuron) > 0 and len(spikes_jaxley) > 0:
    spike_time = spikes_neuron[0]
    t_start = spike_time - 5
    t_end = spike_time + 10
    
    mask_n = (t_neuron >= t_start) & (t_neuron <= t_end)
    mask_j = (t_jaxley >= t_start) & (t_jaxley <= t_end)
    
    axes[2].plot(t_neuron[mask_n], v_neuron[mask_n], 'r-', linewidth=2, label='NEURON')
    axes[2].plot(t_jaxley[mask_j], v_jaxley[mask_j], 'b--', linewidth=2, label='Jaxley')
    axes[2].set_ylabel('Voltage (mV)', fontsize=12)
    axes[2].set_title('Single Spike Detail', fontsize=12)
    axes[2].legend()
    axes[2].grid(True, alpha=0.3)

# Difference
axes[3].plot(t_jaxley, diff, 'r-', linewidth=1)
axes[3].set_xlabel('Time (ms)', fontsize=12)
axes[3].set_ylabel('Difference (mV)', fontsize=12)
axes[3].set_title(f'Jaxley - NEURON (RMSE: {rmse:.3f} mV)', fontsize=12)
axes[3].axhline(0, color='k', linestyle='--', alpha=0.3)
axes[3].grid(True, alpha=0.3) 

plt.tight_layout()
plt.savefig('spiking_comparison.png', dpi=150)
print("\n✓ Comparison plot saved: spiking_comparison.png")

# Success criteria
print("\n" + "="*60)
if rmse < 2.0 and abs(len(spikes_neuron) - len(spikes_jaxley)) <= 1:
    print("✓ EXCELLENT MATCH!")
    print("  Both simulators produce the same spiking behavior!")
elif rmse < 5.0:
    print("✓ GOOD MATCH!")
    print("  Minor differences, but overall behavior matches")
else:
    print("⚠ DIFFERENCES DETECTED")
    print("  Check parameters and channel implementations")
print("="*60)


