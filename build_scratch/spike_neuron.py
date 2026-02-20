# neuron_simulator_csv.py
"""
NEURON simulator using current amplitudes from CSV file
Runs simulation for each amplitude and saves all results
"""

from neuron import h
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os
from neuron.units import ms, mV
import csv


os.environ["MPLCONFIGDIR"] = "/global/u2/h/hitesh/build_scratch/mpl_config"
os.makedirs(os.environ["MPLCONFIGDIR"], exist_ok=True)

output_path = "/global/u2/h/hitesh/build_scratch/output"
os.makedirs(output_path, exist_ok=True)

print("="*60)
print("NEURON SIMULATOR - CSV STIMULUS")
print("="*60)

# ========================================
# LOAD CURRENT AMPLITUDES FROM CSV
# ========================================
print("\n1. Loading current amplitudes from CSV...")

# CHANGE THIS to your CSV file path
csv_file = '/global/homes/h/hitesh/DL4neurons2/stims/5k50kInterChaoticB.csv'  
# Read CSV
try:
    df = pd.read_csv(csv_file)
    
    # Get amplitude column
    # Try different column names
    if 'amp' in df.columns:
        current_amps = df['amp'].values
    elif 'amplitude' in df.columns:
        current_amps = df['amplitude'].values
    elif 'current' in df.columns:
        current_amps = df['current'].values
    else:
        # Assume first column contains amplitudes
        current_amps = df.iloc[:, 0].values
    
    print(f"  ✓ Loaded {len(current_amps)} current amplitudes")
    print(f"  Range: {current_amps.min():.3f} to {current_amps.max():.3f} nA")
    print(f"  Values: {current_amps[:5]}..." if len(current_amps) > 5 else f"  Values: {current_amps}")
    
except FileNotFoundError:
    print(f"  ✗ CSV file not found: {csv_file}")
    print(f"  → Please update csv_file path in the script!")
    import sys
    sys.exit(1)
except Exception as e:
    print(f"  ✗ Error reading CSV: {e}")
    import sys
    sys.exit(1)

# ========================================
# LOAD NEURON MODEL
# ========================================
print("\n2. Loading NEURON model...")

os.chdir("/global/cfs/cdirs/m3513/M1_Hoc_template/HocTemplate/L5_TTPC1_cADpyr232_5/L5_TTPC1_cADpyr232_5/")

# Load template
template_name = 'cADpyr232_L5_TTPC1_b6836fcf6f'
template_hoc = '/global/cfs/cdirs/m3513/M1_Hoc_template/HocTemplate/L5_TTPC1_cADpyr232_5/L5_TTPC1_cADpyr232_5/template.hoc'

h.load_file('stdrun.hoc')
h.load_file('import3d.hoc')
h.load_file(template_hoc)


# Create cell
cell = getattr(h, template_name)(1)
soma = cell.soma[0]

print(f"  ✓ Cell loaded: {template_name}")
print(f"  ✓ Soma: L={soma.L:.1f} µm, diam={soma.diam:.1f} µm")

# ========================================
# RUN SIMULATIONS FOR EACH AMPLITUDE
# ========================================
print("\n3. Running simulations...")

# Storage for all results
all_results = []

stim_data = []
with open(csv_file, 'r') as f:
    reader = csv.reader(f)
    for row in reader:
        stim_data.append(float(row[0]))
 
# 2. Create NEURON Vectors
# stim_vec = h.Vector(stim_data)
# # t_vec = h.Vector([i * h.dt for i in range(len(stim_data))]) # Assumes fixed dt
# # v_vec = h.Vector([soma(0.5)._ref_v for i in range(len(stim_data))]) # Preallocate voltage vector
# # v_vec = h.Vector(5000).record(soma(0.5)._ref_v)
# # v_vec = h.Vector().record(soma(0.5)._ref_v)
# # t_vec = h.Vector().record(h._ref_t)
# t_vec = h.Vector().record(h._ref_t)
# v_vec = h.Vector().record(soma(0.5)._ref_v)


stim_vec = h.Vector(stim_data)

dt = 0.1
h.dt = dt

# Time vector for scheduling the stimulus
t_play = h.Vector([i * dt for i in range(len(stim_data))])

# Recording vectors
v_vec = h.Vector(5000).record(soma(0.5)._ref_v)
t_rec = h.Vector().record(h._ref_t)

# Stimulus
stim = h.IClamp(soma(0.5))
stim.dur = 1e9  # effectively infinite

# Play current
stim_vec.play(stim._ref_amp, t_play)


# 3. Setup the stimulus point process (e.g., IClamp)
# stim = h.IClamp(soma(0.5))
# stim.dur = 500 # Set duration long enough to cover the vector length
 
# 4. Play the vector into the stimulus amplitude
# stim_vec.play(stim._ref_amp, t_vec)



tstop = len(stim_data) * dt
h.finitialize(-65 * mV)
h.continuerun(tstop*ms)



# 7. Convert to numpy
time = np.array(t_play)
voltage = np.array(v_vec)[:len(time)]  # Ensure voltage array matches time length
# 8. Detect spikes


current = np.array(stim_data)

print(len(current), len(time), len(voltage))
# exit()

# =========================
# Plot
# =========================

fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

# Voltage trace
axes[0].plot(time, voltage, 'b')
axes[0].set_ylabel("Voltage (mV)")
axes[0].set_title("Membrane Voltage vs Time")
axes[0].grid(True, alpha=0.3)

# Current trace
axes[1].plot(time[:len(current)], current, 'r')
axes[1].set_xlabel("Time (ms)")
axes[1].set_ylabel("Current (nA)")
axes[1].set_title("Injected Current vs Time")
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
save_file = os.path.join(output_path, "voltage_and_current_01.png")
plt.savefig(save_file, dpi=150)
plt.close()

print("✓ Plot saved to:", save_file)