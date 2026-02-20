"""
Simplest NEURON Simulation
Single compartment + leak channel + current injection
"""

from neuron import h
import numpy as np
import matplotlib.pyplot as plt

print("="*60)
print("SIMPLE NEURON SIMULATION")
print("="*60)

h.load_file("stdrun.hoc")


# 1. Create a single compartment (sphere)
soma = h.Section(name='soma')

# 2. Set geometry
soma.L = 20.0      # Length (diameter) in micrometers
soma.diam = 20.0   # Diameter in micrometers
soma.nseg = 1      # Number of segments (just 1 = single compartment)

# 3. Set biophysics (passive properties)
soma.Ra = 100.0    # Axial resistance (Ohm*cm)
soma.cm = 1.0      # Membrane capacitance (uF/cm^2)

# 4. Insert leak channel
soma.insert('pas')  # 'pas' = passive leak channel
soma.g_pas = 0.0003  # Leak conductance (S/cm^2)
soma.e_pas = -70.0   # Leak reversal potential (mV)

print("\n✓ Created single compartment:")
print(f"  Length: {soma.L} µm")
print(f"  Diameter: {soma.diam} µm")
print(f"  Leak conductance: {soma.g_pas} S/cm²")
print(f"  Resting potential: {soma.e_pas} mV")

# 5. Create current injection (IClamp = current clamp)
stim = h.IClamp(soma(0.5))  # 0.5 = middle of compartment
stim.delay = 100.0   # Start at 100 ms
stim.dur = 500.0     # Duration 500 ms
stim.amp = 0.1       # Amplitude 0.1 nA

print("\n✓ Created stimulus:")
print(f"  Delay: {stim.delay} ms")
print(f"  Duration: {stim.dur} ms")
print(f"  Amplitude: {stim.amp} nA")

# 6. Set up recording
t_vec = h.Vector().record(h._ref_t)              # Time
v_vec = h.Vector().record(soma(0.5)._ref_v)      # Voltage

print("\n✓ Recording voltage from soma")

# 7. Run simulation
h.finitialize(-70.0)  # Initialize to -70 mV
h.continuerun(1000.0)  # Run for 1000 ms

print("\n✓ Simulation complete!")

# 8. Convert to numpy arrays
time = np.array(t_vec)#[:40000]
voltage = np.array(v_vec)#[:40000]

print(voltage.shape, time.shape)

print(f"  Recorded {len(time)} timepoints")
print(f"  Voltage range: {voltage.min():.2f} to {voltage.max():.2f} mV")

# 9. Plot results
fig, axes = plt.subplots(2, 1, figsize=(10, 6))

# Voltage trace
axes[0].plot(time, voltage, 'b-', linewidth=2, label='NEURON')
axes[0].set_ylabel('Voltage (mV)', fontsize=12)
axes[0].set_title('Simple NEURON Simulation', fontsize=14, fontweight='bold')
axes[0].axhline(-70, color='red', linestyle='--', alpha=0.5, label='Rest')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Current trace
current = np.zeros_like(time)
current[(time >= 100) & (time < 600)] = 0.1
axes[1].plot(time, current, 'r-', linewidth=2)
axes[1].set_xlabel('Time (ms)', fontsize=12)
axes[1].set_ylabel('Current (nA)', fontsize=12)
axes[1].set_title('Injected Current', fontsize=12)
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('neuron_simple.png', dpi=150)
print("\n✓ Plot saved: neuron_simple.png")

# 10. Save data for comparison
np.savez('neuron_results.npz', time=time, voltage=voltage, current=current)
print("✓ Data saved: neuron_results.npz")

print("\n" + "="*60)
print("NEURON SIMULATION COMPLETE!")
print("="*60)
