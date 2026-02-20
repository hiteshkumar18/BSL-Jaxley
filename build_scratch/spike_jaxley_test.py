import jax
import jax.numpy as jnp
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import jaxley as jx
from jaxley.channels import HH  # Adding Hodgkin-Huxley for spikes
jax.config.update("jax_platform_name", "cpu")


from jaxley_mod_files.Ca import Ca  # Another example channel
from jaxley_mod_files.Ca_HVA import Ca_HVA  # High-voltage activated calcium channel
from jaxley_mod_files.Ca_LVAst import Ca_LVAst  # Low-voltage activated calcium channel
from jaxley_mod_files.CaDynamics_E2 import CaDynamics_E2  # Calcium dynamics chann
from jaxley_mod_files.Ih import Ih  # Hyperpolarization-activated cation channel
from jaxley_mod_files.SK_E2 import SK_E2  # Example of a custom channel from converted MOD file
from jaxley_mod_files.SKv3_1 import SKv3_1  # Another example channel
from jaxley_mod_files.K_Pst import K_Pst  # Example of a custom channel from converted MOD file
from jaxley_mod_files.K_Tst import K_Tst  # Another example channel
from jaxley_mod_files.Nap_Et2 import Nap_Et2  # Example of a custom channel from converted MOD file
from jaxley_mod_files.NaTa_t import NaTa_t  # Example of a custom channel from converted MOD file
from jaxley_mod_files.NaTs2_t import NaTs2_t  # Another example channel
from jaxley_mod_files.Im import Im  # M-type potassium channel
from jaxley_mod_files.izhi2003a import Izhi2003a  # Izhikevich neuron model as a channel
from jaxley_mod_files.StochKv import StochKv  # Stochastic potassium channel
from jaxley_mod_files.cad_cleaned import cad_cleaned  # Calcium dynamics channel
from jaxley_mod_files.ProbAMPANMDA_EMS import ProbAMPANMDA_EMS  # Probabilistic AMPA receptor channel
from jaxley_mod_files.ProbGABAAB_EMS import ProbGABAAB_EMS  # Probabilistic GABA receptor channel
from jaxley_mod_files.kca import kca  # Potassium channel activated by calcium


from jaxley_mod_files import get_all_channels

# ---------------------------------------------------------
# 1. Load Morphology
# ---------------------------------------------------------
# assign_groups=True allows us to use 'cell.soma' later
cell = jx.read_swc(
    "/global/homes/h/hitesh/build_scratch/output/morphology_export.swc", 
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
# cell.insert(HH())
cell.insert(Ca_LVAst())
cell.insert(Ca_HVA())
cell.insert(Ca())
cell.insert(Ih())
cell.insert(NaTa_t())
cell.insert(NaTs2_t())
cell.insert(Nap_Et2())
cell.insert(SK_E2())
cell.insert(SKv3_1())
cell.insert(K_Pst())
cell.insert(K_Tst())
cell.insert(Im())
# cell.insert(Izhi2003a())
# cell.insert(kca())
# cell.insert(StochKv())
# cell.insert(cad_cleaned())
# cell.insert(ProbAMPANMDA_EMS())
# cell.insert(ProbGABAAB_EMS())

# for channel_class in custom_channels:

#     if channel_class.__name__ in ["StochKv", "Izhi2003a", "SK_E2", "cad_cleaned", "Ca_HVA"]:
#         continue
#     print(f"Inserting: {channel_class.__name__}")
#     cell.insert(channel_class())


# cell.set("gCa_HVAbar", 0.05) 
# cell.set("eca", 120.0)

cell.initialize()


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
soma_loc.record("v")

# Convert stimulus to 2D array (1 location, N time steps) to avoid ndim error
stim_2d = stim_data.reshape(1, -1)

data_stim_object = soma_loc.data_stimulate(stim_2d)

# 4. Pass the object into integrate using 'data_stimuli'
# Use 'delta_t' or 'dt' depending on your Jaxley version
key = jax.random.PRNGKey(42)

results = jx.integrate(
    cell, 
    t_max=t_max, 
    delta_t=dt,  # <-- This was the keyword causing the error
    data_stimuli=data_stim_object,
)

# ---------------------------------------------------------
# 6. Plotting
# ---------------------------------------------------------
# results is a JAX array of shape (1, time_steps)
v_soma = np.array(results).flatten()
time_axis = np.linspace(0, t_max, len(v_soma))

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
plt.savefig("output/jaxley_spike_04.png", dpi=150)
