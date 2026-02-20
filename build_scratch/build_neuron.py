# neuron_simulator.py
"""
Simple NEURON simulator using .hoc file and .mod channels
NO classes - just direct NEURON commands
"""

from neuron import h
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

import os
import pandas as pd
from neuron.units import ms, mV

def stimulus(soma, stim_amp, dt=0.025,v_init=-68):
    ntimepts = len(stim_amp)
    tstop = ntimepts * dt
    stim = h.IClamp(soma(0.5))
    stim.delay = 0

    t_vec = h.Vector().record(h._ref_t)
    v_vec = h.Vector().record(soma(0.5)._ref_v)

    h.dt=dt


    

    stim.amp = stim_amp


    
    # h.cell = soma
    
        
    # stimvals = h.Vector().from_python(stim_amp)
    # stimvals.play(h.dt)
    # print(stim_amp[3000])
    # print(h)
    h.finitialize(v_init)
    h.continuerun(tstop*ms)

    return np.array(t_vec), np.array(v_vec)



os.environ["MPLCONFIGDIR"] = "/global/u2/h/hitesh/build_scratch/mpl_config"
os.makedirs(os.environ["MPLCONFIGDIR"], exist_ok=True)

output_path = "/global/u2/h/hitesh/build_scratch/output"
os.makedirs(output_path, exist_ok=True)

print("="*60)
print("NEURON SIMULATOR")
print("="*60)



os.chdir("/global/cfs/cdirs/m3513/M1_Hoc_template/HocTemplate/L5_TTPC1_cADpyr232_5/L5_TTPC1_cADpyr232_5/")

print("\n1. Loading mechanisms...")


mt = h.MechanismType(0)
mech_count = 0
mname = h.ref('')
print("  Available mechanisms:")
for i in range(mt.count()):
    mt.select(i)
    mt.selected(mname)
    print(f"    - {mname[0]}")
    mech_count += 1

print(f"  ✓ {mech_count} mechanisms loaded")

# ========================================
# LOAD .HOC FILE
# ========================================
print("\n2. Loading .hoc file...")

# CHANGE THIS to your .hoc file path
template_name = 'cADpyr232_L5_TTPC1_b6836fcf6f'  # Name of the template in the .hoc file
constants_hoc = '/global/cfs/cdirs/m3513/M1_Hoc_template/HocTemplate/L5_TTPC1_cADpyr232_5/L5_TTPC1_cADpyr232_5/constants.hoc'
morphology_hoc = '/global/cfs/cdirs/m3513/M1_Hoc_template/HocTemplate/L5_TTPC1_cADpyr232_5/L5_TTPC1_cADpyr232_5/morphology.hoc'
biophysics_hoc = '/global/cfs/cdirs/m3513/M1_Hoc_template/HocTemplate/L5_TTPC1_cADpyr232_5/L5_TTPC1_cADpyr232_5/biophysics.hoc'
synapses_hoc = '/global/cfs/cdirs/m3513/M1_Hoc_template/HocTemplate/L5_TTPC1_cADpyr232_5/L5_TTPC1_cADpyr232_5/synapses/synapses.hoc'
template_hoc = '/global/cfs/cdirs/m3513/M1_Hoc_template/HocTemplate/L5_TTPC1_cADpyr232_5/L5_TTPC1_cADpyr232_5/template.hoc'

h.load_file('stdrun.hoc')
h.load_file('import3d.hoc')
# h.load_file(constants_hoc)
# h.load_file(morphology_hoc)
# h.load_file(biophysics_hoc)
h.load_file(template_hoc)

# h.load_file(hoc_file)

# ========================================
# ACCESS THE CELL
# ========================================
print("\n3. Accessing cell...")


# The .hoc file creates sections - we need to find them
# Common names: soma, soma[0], somatic, SThcell[0].soma

# Try different access patterns:
soma = None

cell = getattr(h, template_name)(1)
soma = cell.soma[0]
# print(soma)
# print("  ✓ Found: h.soma")

# Try 1: Direct soma
try:
    # soma = getattr(h, template_name)(1)
    # soma = h.soma

    print(soma)
    print("  ✓ Found: h.soma")
except:
    pass

# Try 2: Soma array
if soma is None:
    try:
        soma = h.soma[0]
        print("  ✓ Found: h.soma[0]")
    except:
        pass

# Try 3: Somatic array  
if soma is None:
    try:
        soma = h.somatic[0]
        print("  ✓ Found: h.somatic[0]")
    except:
        pass




# stim = h.IClamp(soma(0.5))
# stim.delay = 100
# stim.dur = 500
# stim.amp = 0.3   # nA (try 0.1–1.0)

# # Record
# t = h.Vector().record(h._ref_t)
# v = h.Vector().record(soma(0.5)._ref_v)

# # Simulation control
# h.dt = 0.025
# h.tstop = 800
# h.v_init = -65

# # Run
# h.run()

# plt.figure(figsize=(6,4))
# plt.plot(t, v)
# plt.xlabel("Time (ms)")
# plt.ylabel("Voltage (mV)")
# plt.title("NEURON dummy simulation")
# plt.tight_layout()

# save_file = os.path.join(output_path, "neuron_dummy_sim.png")
# plt.savefig(save_file, dpi=150)
# plt.close()
# print("Plot saved to:", save_file)


# 4. Create stronger current injection (to reach threshold)
stim = h.IClamp(soma(0.5))
stim.delay = 100.0
stim.dur = 7000.0
stim.amp = 0.8 # Stronger current to trigger spikes!

print(f"\n✓ Stimulus:")
print(f"  Amplitude: {stim.amp} nA (strong enough to spike!)")

# 5. Record
t_vec = h.Vector().record(h._ref_t)
v_vec = h.Vector().record(soma(0.5)._ref_v)

# 6. Run
h.finitialize(-65.0)  # Start at -65 mV
h.continuerun(10000.0)
# stim = pd.read_csv("/global/homes/h/hitesh/DL4neurons2/stims/5k50kInterChaoticB.csv", header=None).values.flatten()
# time, voltage = stimulus(soma, stim)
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
save_file = os.path.join(output_path, "neuron_dummy_sim.png")
plt.savefig(save_file, dpi=150)
plt.close()
print("Plot saved to:", save_file)
print("\n✓ Plot saved: neuron_spiking.png")

# 10. Save
np.savez('neuron_spiking.npz', time=time, voltage=voltage, current=current, spikes=spikes)
print("✓ Data saved: neuron_spiking.npz")

print("\n" + "="*60)
print(f"NEURON SPIKING SIMULATION COMPLETE!")
print(f"{len(spikes)} spikes generated!")
print("="*60)