import jax
import jax.numpy as jnp
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import jaxley as jx
from jaxley.channels import HH  # Adding Hodgkin-Huxley for spikes
jax.config.update("jax_platform_name", "cpu")
from jaxley.channels import Leak
from jaxley_mech.channels.l5pc import *
from jaxley.morphology import distance_direct


# ---------------------------------------------------------
# 1. Load Morphology
# ---------------------------------------------------------
# assign_groups=True allows us to use 'cell.soma' later
cell = jx.read_swc(
    "output/morphology_fixed.swc", 
    ncomp=4, 
    assign_groups=True
)

# ---------------------------------------------------------
# 2. d_lambda Discretization Loop
# ---------------------------------------------------------
frequency = 100.0
d_lambda = 0.1 

for branch in cell.branches:
    # Access parameters from the nodes DataFrame
    diameter = 2 * branch.nodes["radius"].to_numpy()[0]
    c_m = branch.nodes["capacitance"].to_numpy()[0]
    r_a = branch.nodes["axial_resistivity"].to_numpy()[0]
    l = branch.nodes["length"].to_numpy()[0]

    # Calculate space constant at 100Hz
    lambda_f = 1e5 * np.sqrt(diameter / (4 * np.pi * frequency * c_m * r_a))
    
    # Calculate number of compartments (must be odd for symmetry)
    ncomp = int((l / (d_lambda * lambda_f) + 0.9) / 2) * 2 + 1
    ncomp = max(1, ncomp) 
    
    branch.set_ncomp(ncomp, initialize=False)

# Rebuild morphology indices
cell.initialize()

# ---------------------------------------------------------
# 3. Insert Physics (Ion Channels)
# ---------------------------------------------------------
# We insert HH channels so the cell can actually produce spikes


# for channel_class in custom_channels:

#     if channel_class.__name__ in ["StochKv", "Izhi2003a", "SK_E2", "cad_cleaned", "Ca_HVA"]:
#         continue
#     print(f"Inserting: {channel_class.__name__}")
#     cell.insert(channel_class())

cell.apical.insert(NaTs2T())
cell.apical.insert(SKv3_1())
cell.apical.insert(M())
cell.basal.insert(H())


cell.axon.insert(NaTaT())
cell.axon.insert(KTst())
cell.axon.insert(NapEt2())
cell.axon.insert(SKE2())
cell.axon.insert(CaHVA())
cell.axon.insert(KPst())
cell.axon.insert(CaLVA())
cell.axon.insert(Leak())

cell.soma.insert(SKv3_1())
cell.soma.insert(NaTs2T())
cell.soma.insert(CaLVA())
cell.soma.insert(Leak())
cell.insert(Leak())



cell.axon.set("capacitance", 1.0) 
cell.soma.set("capacitance", 1.0) 

cell.apical.set("NaTs2T_gNaTs2T", 0.026145)
cell.apical.set("SKv3_1_gSKv3_1", 0.004226)
cell.apical.set("M_gM", 0.000143)

# cell.apical.set("H_gH", 8e-05)
cell.basal.set("H_gH", 8e-05)



cell.axon.set("NaTaT_gNaTaT", 3.137968)
cell.axon.set("KTst_gKTst", 0.089259)
cell.axon.set("NapEt2_gNapEt2", 0.006827)
cell.axon.set("SKE2_gSKE2", 0.007104)
cell.axon.set("CaHVA_gCaHVA", 0.00099)
cell.axon.set("KPst_gKPst", 0.973538)
cell.axon.set("CaLVA_gCaLVA", 0.008752)


cell.axon.set("Leak_gLeak", 3e-05)

cell.soma.set("SKv3_1_gSKv3_1", 0.303472)
cell.soma.set("NaTs2T_gNaTs2T", 0.983955)
cell.soma.set("CaLVA_gCaLVA", 0.000333)
cell.soma.set("Leak_gLeak", 3e-05)
cell.set("Leak_eLeak", -75.0)


# Super compact - print everything
for loc in ['soma','axon','basal','apical']:
    if hasattr(cell, loc):
        print(f"\n{loc}:")
        sec = getattr(cell, loc)
        for p in sec.nodes.columns:
            if 'g' in p or 'e' in p:  # Channel parameters usually have g or e
                print(f"  {p}: {sec.nodes[p].unique()[0]}")

cell.initialize()
cell.init_states()


# Finalize the model for the JAX solver

# print(f"Model built with {len(cell.nodes)} compartments and {len(cell.branches)} branches.")

# ---------------------------------------------------------
# 4. Setup Stimulus from CSV
# ---------------------------------------------------------
csv_path = "/global/homes/h/hitesh/DL4neurons2/stims/5k50kInterChaoticB.csv"
stim_data = pd.read_csv(csv_path).iloc[:, 0].values

dt = 0.1  # ms
t_max = len(stim_data) * dt

# Identify the soma location (Branch 0, center)
soma_loc = cell.soma.branch(0).loc(0.5)

# Record voltage at this location
# soma_loc.record("v")

# Convert stimulus to 2D array (1 location, N time steps) to avoid ndim error
stim_2d = stim_data.reshape(1, -1)

data_stim_object = soma_loc.data_stimulate(stim_2d)
# soma_loc.data_stimulate(stim_2d)
soma_loc.record("v")


# 4. Pass the object into integrate using 'data_stimuli'
# Use 'delta_t' or 'dt' depending on your Jaxley version
cell.delete_stimuli()

cell.set("v", -65.0)  # Set initial voltage to -65 mV
cell.init_states()

results = jx.integrate(
    cell, 
    t_max=t_max, 
    delta_t=dt,  # <-- This was the keyword causing the error
    data_stimuli=data_stim_object,
)


# 6. Plotting
# ---------------------------------------------------------
# results is a JAX array of shape (1, time_steps)
v_soma = np.array(results).flatten()[:len(stim_data)]  # Flatten and trim to stimulus length
time_axis = np.linspace(0, t_max, len(v_soma))
print(len(time_axis))

plt.figure(figsize=(12, 8))

# Voltage Plot
plt.subplot(2, 1, 1)
plt.plot(time_axis, v_soma, color='blue')
plt.ylabel("Soma Voltage (mV)")
plt.title("Jaxley Simulation: SWC + d_lambda + HH + CSV Stimulus")
plt.grid(True, alpha=0.3)

# Stimulus Plot
plt.subplot(2, 1, 2)
plt.plot(time_axis[:len(stim_data)], stim_data, color='red')
plt.ylabel("Injected Current (nA)")
plt.xlabel("Time (ms)")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("output/jaxley_spike_Feb19_01.png", dpi=150)
