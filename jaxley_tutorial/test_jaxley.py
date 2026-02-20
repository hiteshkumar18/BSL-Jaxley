"""
Simplest Jaxley Simulation
Single compartment + leak channel + current injection
"""
from jaxley.channels import Na, K, Leak
import jaxley as jx
import jax.numpy as jnp
from jaxley.channels import Na, K, Leak
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

print("="*60)
print("SIMPLE JAXLEY SIMULATION")
print("="*60)

# 1. Create a single compartment
comp = jx.Compartment()

print("\n✓ Created single compartment")

# 2. Insert leak channel
comp.insert(Leak())

print("✓ Inserted leak channel")

# 3. Set parameters (matching NEURON)
comp.set("length", 20.0)              # µm
comp.set("radius", 10.0)              # µm (radius = diameter/2)
comp.set("axial_resistivity", 100.0)  # Ohm*cm
comp.set("capacitance", 1.0)          # µF/cm²

# Leak channel parameters
comp.set("Leak_gLeak", 0.0003)   # Note: Leak_gLeak (not gLeak_Leak)
comp.set("Leak_eLeak", -70.0)  


print("\n  Parameters:")
print(f"  Length: 20.0 µm")
print(f"  Radius: 10.0 µm (diameter: 20.0 µm)")
print(f"  Leak conductance: 0.0003 S/cm²")
print(f"  Resting potential: -70.0 mV")

# 4. Create stimulus (matching NEURON)
delta_t = 0.025  # Time step in ms
t_max = 1000.0   # Total time in ms

current = jx.step_current(
    i_delay=100.0,   # ms
    i_dur=500.0,     # ms
    i_amp=0.1,       # nA
    delta_t=delta_t,
    t_max=t_max
)

print("\n✓ Created stimulus:")
print(f"  Delay: 100.0 ms")
print(f"  Duration: 500.0 ms")
print(f"  Amplitude: 0.1 nA")

# 5. Apply stimulus and set up recording
comp.stimulate(current)
comp.record()

print("\n✓ Recording voltage from compartment")

# 6. Run simulation
print("\n✓ Running simulation...")
voltages = jx.integrate(comp, delta_t=delta_t)

print("✓ Simulation complete!")

# 7. Prepare data
time = np.arange(0, t_max, delta_t)
voltage = np.array(voltages[0])
voltage = voltage[:len(time)]  # Ensure matching lengths

print(time.shape, voltage.shape)

print(f"  Recorded {len(time)} timepoints")
print(f"  Voltage range: {voltage.min():.2f} to {voltage.max():.2f} mV")

# 8. Plot results
fig, axes = plt.subplots(2, 1, figsize=(10, 6))

# Voltage trace
axes[0].plot(time, voltage, 'g-', linewidth=2, label='Jaxley')
axes[0].set_ylabel('Voltage (mV)', fontsize=12)
axes[0].set_title('Simple Jaxley Simulation', fontsize=14, fontweight='bold')
axes[0].axhline(-70, color='red', linestyle='--', alpha=0.5, label='Rest')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Current trace
current_array = np.zeros_like(time)
current_array[(time >= 100) & (time < 600)] = 0.1
axes[1].plot(time, current_array, 'r-', linewidth=2)
axes[1].set_xlabel('Time (ms)', fontsize=12)
axes[1].set_ylabel('Current (nA)', fontsize=12)
axes[1].set_title('Injected Current', fontsize=12)
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('jaxley_simple.png', dpi=150)
print("\n✓ Plot saved: jaxley_simple.png")

# 9. Save data for comparison
np.savez('jaxley_results.npz', time=time, voltage=voltage, current=current_array)
print("✓ Data saved: jaxley_results.npz")

print("\n" + "="*60)
print("JAXLEY SIMULATION COMPLETE!")
print("="*60)
