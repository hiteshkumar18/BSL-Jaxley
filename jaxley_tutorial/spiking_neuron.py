"""
Spiking NEURON Simulation
Single compartment + Hodgkin-Huxley channels
"""

from neuron import h
import numpy as np
import matplotlib.pyplot as plt

h.load_file("stdrun.hoc")

print("="*60)
print("SPIKING NEURON SIMULATION")
print("="*60)

# 1. Create compartment
soma = h.Section(name='soma')
soma.L = 20.0
soma.diam = 20.0
soma.nseg = 1

# 2. Set biophysics
soma.Ra = 100.0
soma.cm = 1.0

# 3. Insert Hodgkin-Huxley channels (active!)
soma.insert('hh')

# HH channel parameters (defaults are good)
print("\n✓ Inserted Hodgkin-Huxley channels:")
print(f"  gnabar: {soma.gnabar_hh} S/cm² (Sodium)")
print(f"  gkbar:  {soma.gkbar_hh} S/cm² (Potassium)")
print(f"  gl:     {soma.gl_hh} S/cm² (Leak)")

# 4. Create stronger current injection (to reach threshold)
stim = h.IClamp(soma(0.5))
stim.delay = 100.0
stim.dur = 500.0
stim.amp = 0.3  # Stronger current to trigger spikes!

print(f"\n✓ Stimulus:")
print(f"  Amplitude: {stim.amp} nA (strong enough to spike!)")

# 5. Record
t_vec = h.Vector().record(h._ref_t)
v_vec = h.Vector().record(soma(0.5)._ref_v)

# 6. Run
h.finitialize(-65.0)  # Start at -65 mV
h.continuerun(1000.0)

print("\n✓ Simulation complete!")

# 7. Convert to numpy
time = np.array(t_vec)
voltage = np.array(v_vec)

# 8. Detect spikes
spike_threshold = -20  # mV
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
axes[0].plot(time, voltage, 'b-', linewidth=1.5, label='NEURON')
axes[0].set_ylabel('Voltage (mV)', fontsize=12)
axes[0].set_title('Spiking NEURON Simulation - Full Trace', fontsize=14, fontweight='bold')
axes[0].axhline(spike_threshold, color='red', linestyle='--', alpha=0.5, label='Spike threshold')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Zoom on first spike
if len(spikes) > 0:
    t_start = spikes[0] - 10
    t_end = spikes[0] + 20
    mask = (time >= t_start) & (time <= t_end)
    axes[1].plot(time[mask], voltage[mask], 'b-', linewidth=2)
    axes[1].set_ylabel('Voltage (mV)', fontsize=12)
    axes[1].set_title(f'Zoom: First Spike at {spikes[0]:.1f} ms', fontsize=12)
    axes[1].grid(True, alpha=0.3)
else:
    axes[1].text(0.5, 0.5, 'No spikes detected!', 
                ha='center', va='center', transform=axes[1].transAxes, fontsize=14)

# Current
current = np.zeros_like(time)
current[(time >= 100) & (time < 600)] = 0.3
axes[2].plot(time, current, 'r-', linewidth=2)
axes[2].set_xlabel('Time (ms)', fontsize=12)
axes[2].set_ylabel('Current (nA)', fontsize=12)
axes[2].set_title('Injected Current', fontsize=12)
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('neuron_spiking.png', dpi=150)
print("\n✓ Plot saved: neuron_spiking.png")

# 10. Save
np.savez('neuron_spiking.npz', time=time, voltage=voltage, current=current, spikes=spikes)
print("✓ Data saved: neuron_spiking.npz")

print("\n" + "="*60)
print(f"NEURON SPIKING SIMULATION COMPLETE!")
print(f"{len(spikes)} spikes generated!")
print("="*60)
