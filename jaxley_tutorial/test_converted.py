"""
Build a neuron with converted BBP channels
Compare Jaxley vs NEURON side-by-side
"""

import sys
sys.path.insert(0, 'jaxley_channels/converted')

import jaxley as jx
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from neuron import h

print("="*60)
print("BUILDING NEURON WITH CONVERTED CHANNELS")
print("="*60)

# ========================================
# PART 1: BUILD JAXLEY NEURON
# ========================================
print("\n1. Building Jaxley neuron...")

# Create compartment
comp_jx = jx.Compartment()

# Import and insert converted channels
print("\nInserting converted channels:")
channels_inserted = []

try:
    from NaTa_t import NaTa_t
    comp_jx.insert(NaTa_t())
    channels_inserted.append('NaTa_t')
    print("  ✓ NaTa_t (transient sodium)")
except Exception as e:
    print(f"  ✗ NaTa_t: {e}")

try:
    from SKv3_1 import SKv3_1
    comp_jx.insert(SKv3_1())
    channels_inserted.append('SKv3_1')
    print("  ✓ SKv3_1 (delayed rectifier K+)")
except Exception as e:
    print(f"  ✗ SKv3_1: {e}")

try:
    from Nap_Et2 import Nap_Et2
    comp_jx.insert(Nap_Et2())
    channels_inserted.append('Nap_Et2')
    print("  ✓ Nap_Et2 (persistent sodium)")
except Exception as e:
    print(f"  ✗ Nap_Et2: {e}")

try:
    from K_Pst import K_Pst
    comp_jx.insert(K_Pst())
    channels_inserted.append('K_Pst')
    print("  ✓ K_Pst (persistent K+)")
except Exception as e:
    print(f"  ✗ K_Pst: {e}")

try:
    from Ih import Ih
    comp_jx.insert(Ih())
    channels_inserted.append('Ih')
    print("  ✓ Ih (HCN)")
except Exception as e:
    print(f"  ✗ Ih: {e}")

print(f"\n✓ Inserted {len(channels_inserted)} channels")

# Set structural parameters
comp_jx.set("length", 30.0)
comp_jx.set("radius", 15.0)
comp_jx.set("axial_resistivity", 100.0)
comp_jx.set("capacitance", 1.0)

print("\n✓ Set structural parameters")

# Check available parameters
print("\nAvailable channel parameters:")
all_params = comp_jx.nodes.columns.tolist()
channel_params = [p for p in all_params if any(ch in p for ch in channels_inserted)]
for p in channel_params[:15]:
    print(f"  - {p}")
if len(channel_params) > 15:
    print(f"  ... and {len(channel_params)-15} more")

# Set channel conductances
# Note: Parameter names might vary - adjust as needed!
print("\nSetting channel conductances...")

try:
    # Try common naming patterns
    # Pattern 1: ChannelName_parameter
    # comp_jx.set("gbar_NaTa_t", 2.0)
    comp_jx.set("gbar_NaTa_t", 0.7)
    print("  ✓ NaTa_t conductance set")
except:
    try:
        # Pattern 2: parameter_ChannelName
        comp_jx.set("gbar_NaTa_t", 2.0)
        print("  ✓ NaTa_t conductance set (alt)")
    except Exception as e:
        print(f"  ⚠ Could not set NaTa_t: {e}")
        print(f"    Available: {[p for p in channel_params if 'NaTa' in p]}")

try:
    comp_jx.set("gbar_SKv3_1", 0.7)
    print("  ✓ SKv3_1 conductance set")
except:
    try:
        comp_jx.set("gbar_SKv3_1", 0.7)
        print("  ✓ SKv3_1 conductance set (alt)")
    except Exception as e:
        print(f"  ⚠ Could not set SKv3_1: {e}")

# Create stimulus
delta_t = 0.025
t_max = 1000.0

current = jx.step_current(
    i_delay=100.0,
    i_dur=500.0,
    i_amp=0.5,
    delta_t=delta_t,
    t_max=t_max
)

comp_jx.stimulate(current)
comp_jx.record()

print("\n✓ Stimulus configured (0.5 nA, 100-600 ms)")

# Run simulation
print("\n✓ Running Jaxley simulation...")
try:
    v_jaxley = jx.integrate(comp_jx, delta_t=delta_t)
    t_jaxley = np.arange(0, t_max, delta_t)
    
    print(f"✓ Jaxley simulation complete!")
    print(f"  Voltage: {v_jaxley.min():.1f} to {v_jaxley.max():.1f} mV")
    
    # Detect spikes
    spike_threshold = 0
    spikes_jx = []
    v_jx_array = np.array(v_jaxley[0])
    for i in range(1, len(v_jx_array)):
        if v_jx_array[i] > spike_threshold and v_jx_array[i-1] <= spike_threshold:
            spikes_jx.append(t_jaxley[i])
    
    print(f"  Spikes: {len(spikes_jx)}")
    if len(spikes_jx) > 0:
        print(f"  First spike: {spikes_jx[0]:.1f} ms")
    
except Exception as e:
    print(f"✗ Jaxley simulation failed: {e}")
    print("\nTroubleshooting:")
    print("1. Check parameter names match what's available")
    print("2. Print comp_jx.nodes.columns to see exact names")
    print("3. Adjust parameter setting code above")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# ========================================
# PART 2: BUILD NEURON VERSION
# ========================================
print("\n" + "="*60)
print("2. Building NEURON version...")

# Create soma
soma = h.Section(name='soma')
soma.L = 30.0
soma.diam = 30.0  # diameter = 2 * radius
soma.nseg = 1
soma.Ra = 100.0
soma.cm = 1.0

print("✓ Created soma")

# Insert same channels
print("\nInserting channels in NEURON:")
for channel in channels_inserted:
    soma.insert(channel)
    print(f"  ✓ {channel}")

# Set conductances to match Jaxley
print("\nSetting conductances...")
try:
    soma.gNaTa_tbar_NaTa_t = 2.0
    print("  ✓ NaTa_t: 2.0 S/cm²")
except:
    print("  ⚠ Could not set gNaTa_tbar_NaTa_t")

try:
    soma.gSKv3_1bar_SKv3_1 = 0.7
    print("  ✓ SKv3_1: 0.7 S/cm²")
except:
    print("  ⚠ Could not set gSKv3_1bar_SKv3_1")

# Set defaults for other channels
for channel in channels_inserted:
    if channel not in ['NaTa_t', 'SKv3_1']:
        print(f"  ✓ {channel}: using defaults")

# Create stimulus
stim = h.IClamp(soma(0.5))
stim.delay = 100.0
stim.dur = 500.0
stim.amp = 0.5

print("\n✓ Stimulus configured (matching Jaxley)")

# Record
t_vec = h.Vector().record(h._ref_t)
v_vec = h.Vector().record(soma(0.5)._ref_v)

# Run
print("\n✓ Running NEURON simulation...")
h.finitialize(-65.0)
h.continuerun(1000.0)

t_neuron = np.array(t_vec)
v_neuron = np.array(v_vec)

print(f"✓ NEURON simulation complete!")
print(f"  Voltage: {v_neuron.min():.1f} to {v_neuron.max():.1f} mV")

# Detect spikes
spikes_neuron = []
for i in range(1, len(v_neuron)):
    if v_neuron[i] > spike_threshold and v_neuron[i-1] <= spike_threshold:
        spikes_neuron.append(t_neuron[i])

print(f"  Spikes: {len(spikes_neuron)}")
if len(spikes_neuron) > 0:
    print(f"  First spike: {spikes_neuron[0]:.1f} ms")

# ========================================
# PART 3: COMPARE RESULTS
# ========================================
print("\n" + "="*60)
print("3. Comparing NEURON vs Jaxley...")

# Interpolate for comparison
v_neuron_interp = np.interp(t_jaxley, t_neuron, v_neuron)
v_jx_array = v_jx_array[:len(v_neuron_interp)]  # Assuming v_jaxley is a list of arrays
diff = v_jx_array - v_neuron_interp

# Calculate metrics
rmse = np.sqrt(np.mean(diff**2))
max_diff = np.max(np.abs(diff))
mean_v_neuron = np.mean(v_neuron)
mean_v_jaxley = np.mean(v_jx_array)

print(f"\n{'='*60}")
print("COMPARISON RESULTS")
print(f"{'='*60}")
print(f"RMSE:              {rmse:.3f} mV")
print(f"Max difference:    {max_diff:.3f} mV")
print(f"Mean V (NEURON):   {mean_v_neuron:.2f} mV")
print(f"Mean V (Jaxley):   {mean_v_jaxley:.2f} mV")
print(f"Spikes (NEURON):   {len(spikes_neuron)}")
print(f"Spikes (Jaxley):   {len(spikes_jx)}")
print(f"{'='*60}")

# Spike timing comparison
if len(spikes_neuron) > 0 and len(spikes_jx) > 0:
    n_compare = min(len(spikes_neuron), len(spikes_jx), 10)
    if n_compare > 0:
        spike_diffs = [abs(spikes_neuron[i] - spikes_jx[i]) for i in range(n_compare)]
        mean_spike_diff = np.mean(spike_diffs)
        print(f"Mean spike timing error: {mean_spike_diff:.3f} ms")

# ========================================
# PART 4: PLOT RESULTS
# ========================================
print("\n4. Creating plots...")

fig, axes = plt.subplots(4, 1, figsize=(14, 12))

# Full trace overlay
axes[0].plot(t_neuron, v_neuron, 'b-', linewidth=1.5, label='NEURON (original)', alpha=0.8)
axes[0].plot(t_jaxley, v_jx_array, 'g--', linewidth=1.5, label='Jaxley (converted)', alpha=0.8)
axes[0].set_ylabel('Voltage (mV)', fontsize=12)
axes[0].set_title('Converted BBP Channels: NEURON vs Jaxley', fontsize=14, fontweight='bold')
axes[0].legend(fontsize=11)
axes[0].grid(True, alpha=0.3)
axes[0].axhline(spike_threshold, color='red', linestyle=':', alpha=0.5, label='Spike threshold')

# Zoomed view (stimulus period)
axes[1].plot(t_neuron, v_neuron, 'b-', linewidth=2, alpha=0.8)
axes[1].plot(t_jaxley, v_jx_array, 'g--', linewidth=2, alpha=0.8)
axes[1].set_xlim(90, 650)
axes[1].set_ylabel('Voltage (mV)', fontsize=12)
axes[1].set_title('Zoomed: Stimulus Period (100-600 ms)', fontsize=12)
axes[1].grid(True, alpha=0.3)

# Single spike detail (if spikes exist)
if len(spikes_neuron) > 0 and len(spikes_jx) > 0:
    spike_time = spikes_neuron[0]
    t_start = spike_time - 5
    t_end = spike_time + 15
    
    mask_n = (t_neuron >= t_start) & (t_neuron <= t_end)
    mask_j = (t_jaxley >= t_start) & (t_jaxley <= t_end)
    
    axes[2].plot(t_neuron[mask_n], v_neuron[mask_n], 'b-', linewidth=2.5, label='NEURON')
    axes[2].plot(t_jaxley[mask_j], v_jx_array[mask_j], 'g--', linewidth=2.5, label='Jaxley')
    axes[2].set_ylabel('Voltage (mV)', fontsize=12)
    axes[2].set_title(f'Single Spike Detail (First spike ~{spike_time:.1f} ms)', fontsize=12)
    axes[2].legend()
    axes[2].grid(True, alpha=0.3)
else:
    axes[2].text(0.5, 0.5, 'No spikes detected\n(Increase stimulus amplitude)', 
                ha='center', va='center', transform=axes[2].transAxes, fontsize=12)
    axes[2].set_ylabel('Voltage (mV)')

# Difference plot
axes[3].plot(t_jaxley, diff, 'r-', linewidth=1.5)
axes[3].set_xlabel('Time (ms)', fontsize=12)
axes[3].set_ylabel('Difference (mV)', fontsize=12)
axes[3].set_title(f'Jaxley - NEURON (RMSE: {rmse:.3f} mV)', fontsize=12)
axes[3].axhline(0, color='k', linestyle='--', alpha=0.5)
axes[3].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('converted_neuron_comparison.png', dpi=150)
print("✓ Plot saved: converted_neuron_comparison.png")

# ========================================
# PART 5: SUMMARY & CONCLUSION
# ========================================
print("\n" + "="*60)
print("FINAL ASSESSMENT")
print("="*60)

if rmse < 2.0:
    print("✓✓✓ EXCELLENT MATCH! ✓✓✓")
    print("Your converted channels are nearly identical to NEURON!")
    print("Conversion was successful!")
elif rmse < 5.0:
    print("✓✓ VERY GOOD MATCH! ✓✓")
    print("Converted channels match NEURON very closely.")
    print("Minor differences likely due to numerical methods.")
elif rmse < 10.0:
    print("✓ GOOD MATCH!")
    print("Converted channels work but show some differences.")
    print("May need parameter tuning or check channel implementations.")
else:
    print("⚠ DIFFERENCES DETECTED")
    print("Significant mismatch - check:")
    print("  - Parameter names and values")
    print("  - Channel implementations")
    print("  - Initial conditions")

print("\nChannels tested: " + ", ".join(channels_inserted))
print(f"Total channels: {len(channels_inserted)}")

print("="*60)
print("\n✓ Comparison complete!")
print("Check 'converted_neuron_comparison.png' for visual results")
print("="*60)