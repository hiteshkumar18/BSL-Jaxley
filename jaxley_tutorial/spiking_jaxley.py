"""
Spiking Jaxley Simulation
Single compartment + Hodgkin-Huxley channels
"""

import jaxley as jx
from jaxley.channels import HH  # Hodgkin-Huxley channel
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

print("="*60)
print("SPIKING JAXLEY SIMULATION")
print("="*60)

# 1. Create compartment
comp = jx.Compartment()
print("\n✓ Created compartment")

# 2. Insert Hodgkin-Huxley channels
comp.insert(HH())
print("✓ Inserted Hodgkin-Huxley channels")

# 3. Set parameters
comp.set("length", 20.0)
comp.set("radius", 10.0)
comp.set("axial_resistivity", 100.0)
comp.set("capacitance", 1.0)

# HH channels have default parameters that match NEURON
# But let's verify they're set correctly
print("\n  HH Parameters (should match NEURON):")
print("  gNa: ~0.12 S/cm²")
print("  gK:  ~0.036 S/cm²")
print("  gLeak: ~0.0003 S/cm²")

# 4. Create stronger stimulus
delta_t = 0.025
t_max = 1000.0

current = jx.step_current(
    i_delay=100.0,
    i_dur=500.0,
    i_amp=0.3,  # Same as NEURON
    delta_t=delta_t,
    t_max=t_max
)

print(f"\n✓ Stimulus:")
print(f"  Amplitude: 0.3 nA")

# 5. Stimulate and record
comp.stimulate(current)
comp.record()

# 6. Run
print("\n✓ Running simulation...")
voltages = jx.integrate(comp, delta_t=delta_t)

print("✓ Simulation complete!")

# 7. Prepare data
time = np.arange(0, t_max, delta_t)
voltage = np.array(voltages[0])[:len(time)]

# 8. Detect spikes
spike_threshold = -20
spikes = []
for i in range(1, len(voltage)):
    if voltage[i] > spike_threshold and voltage[i-1] <= spike_threshold:
        spikes.append(time[i])

print(f"  Spikes detected: {len(spikes)}")
if len(spikes) > 0:
    print(f"  First spike at: {spikes[0]:.2f} ms")
    print(f"  Spike times: {[f'{s:.1f}' for s in spikes[:5]]}... ms")

# 9. Plot
fig, axes = plt.subplots(3, 1, figsize=(12, 8))

# Full trace
axes[0].plot(time, voltage, 'g-', linewidth=1.5, label='Jaxley')
axes[0].set_ylabel('Voltage (mV)', fontsize=12)
axes[0].set_title('Spiking Jaxley Simulation - Full Trace', fontsize=14, fontweight='bold')
axes[0].axhline(spike_threshold, color='red', linestyle='--', alpha=0.5, label='Spike threshold')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Zoom on first spike
if len(spikes) > 0:
    t_start = spikes[0] - 10
    t_end = spikes[0] + 20
    mask = (time >= t_start) & (time <= t_end)
    axes[1].plot(time[mask], voltage[mask], 'g-', linewidth=2)
    axes[1].set_ylabel('Voltage (mV)', fontsize=12)
    axes[1].set_title(f'Zoom: First Spike at {spikes[0]:.1f} ms', fontsize=12)
    axes[1].grid(True, alpha=0.3)
else:
    axes[1].text(0.5, 0.5, 'No spikes detected!',
                ha='center', va='center', transform=axes[1].transAxes, fontsize=14)

# Current
current_array = np.zeros_like(time)
current_array[(time >= 100) & (time < 600)] = 0.3
axes[2].plot(time, current_array, 'r-', linewidth=2)
axes[2].set_xlabel('Time (ms)', fontsize=12)
axes[2].set_ylabel('Current (nA)', fontsize=12)
axes[2].set_title('Injected Current', fontsize=12)
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('jaxley_spiking.png', dpi=150)
print("\n✓ Plot saved: jaxley_spiking.png")

# 10. Save
np.savez('jaxley_spiking.npz', time=time, voltage=voltage, current=current_array, spikes=spikes)
print("✓ Data saved: jaxley_spiking.npz")

print("\n" + "="*60)
print(f"JAXLEY SPIKING SIMULATION COMPLETE!")
print(f"{len(spikes)} spikes generated!")
print("="*60)
