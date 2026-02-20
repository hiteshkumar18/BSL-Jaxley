import matplotlib.pyplot as plt
import jaxley as jx
from jaxley.morphology import morph_delete, morph_connect
import numpy as np

# Read cell from SWC.

cell = jx.read_swc("/global/homes/h/hitesh/build_scratch/output/morphology_fixed.swc", ncomp=4)
# cell.branch(1).set_ncomp(4)
print(cell.show())


# Reasonable default values for most models.
frequency = 100.0
d_lambda = 0.1  # Larger -> more coarse-grained.

for branch in cell.branches:
    # print(f"Branch {branch}" )
    diameter = 2 * branch.nodes["radius"].to_numpy()[0]
    # print(f"Diameter: {diameter}")
    c_m = branch.nodes["capacitance"].to_numpy()[0]
    r_a = branch.nodes["axial_resistivity"].to_numpy()[0]
    l = branch.nodes["length"].to_numpy()[0]

    lambda_f = 1e5 * np.sqrt(diameter / (4 * np.pi * frequency * c_m * r_a))
    ncomp = int((l / (d_lambda * lambda_f) + 0.9) / 2) * 2 + 1
    branch.set_ncomp(ncomp, initialize=False)
  
# After the loop, you have to run `cell.initialize()` because we passed
# `set_ncomp(..., initialize=False)` for speeding up the loop over branches.
cell.initialize()

cell.vis()
plt.axis("off")
plt.title("L5PC")
plt.axis("square")
plt.savefig("output/jaxley_test_07.png", dpi=150)

fig, ax = plt.subplots(1, 1, figsize=(5, 5))
# define colorwheel with 10 colors
colors = plt.cm.tab10.colors
for i, branch in enumerate(cell.branches):
    branch.vis(ax=ax, color=colors[i % 10])
plt.axis("off")
plt.title("Branches")
plt.axis("square")
plt.savefig("output/jaxley_test_08.png", dpi=150)


# import pandas as pd
# import numpy as np

# swc = pd.read_csv("/global/homes/h/hitesh/build_scratch/jaxley_swc/test_01.swc", sep=" ", comment="#", header=None)
# swc.columns = ["id","type","x","y","z","r","parent"]

# # 1. Find all roots
# roots = swc[swc.parent == -1]

# print("Roots:", len(roots))

# # 2. Create artificial soma
# new_id = swc.id.max() + 1
# soma = pd.DataFrame([{
#     "id": new_id,
#     "type": 1,          # soma
#     "x": roots.x.mean(),
#     "y": roots.y.mean(),
#     "z": roots.z.mean(),
#     "r": roots.r.max()*2,   # fat soma
#     "parent": -1
# }])

# # 3. Attach all roots to soma
# for rid in roots.id:
#     swc.loc[swc.id == rid, "parent"] = new_id

# # 4. Append soma
# swc = pd.concat([swc, soma], ignore_index=True)

# swc.to_csv("/global/homes/h/hitesh/build_scratch/jaxley_swc/test_01_fixed.swc", sep=" ", header=False, index=False)



# swc = pd.read_csv("/global/homes/h/hitesh/build_scratch/jaxley_swc/test_01_fixed.swc", sep=" ", comment="#", header=None)
# swc.columns = ["id","type","x","y","z","r","parent"]

# print("Number of roots:", (swc["parent"] == -1).sum())
# print("Min parent:", swc["parent"].min())
# print("Max parent:", swc["parent"].max())

print(f"  ✓ After refinement: {len(cell.nodes)} compartments")

# ========================================
# INSPECT CHANNEL PARAMETERS
# ========================================
print("\n2. Inspecting available parameters...")

# Get all column names from the nodes dataframe
all_params = cell.nodes.columns.tolist()

print(f"\n  Total parameters: {len(all_params)}")

# Separate into categories
structural_params = ['x', 'y', 'z', 'radius', 'length', 'area', 'volume', 
                     'axial_resistivity', 'capacitance']
membrane_params = ['v']
control_params = ['controlled_by_param']

# Find channel-related parameters
# These typically have format: ChannelName_parameter or parameter_ChannelName
channel_params = []
for param in all_params:
    if param not in structural_params and param not in membrane_params and param not in control_params:
        # Skip local and global parameters
        if not param.startswith('local_') and not param.startswith('global_'):
            channel_params.append(param)

print(f"\n  Structural parameters: {len(structural_params)}")
print(f"  Channel parameters: {len(channel_params)}")

# ========================================
# IDENTIFY CHANNELS
# ========================================
print("\n3. Identifying ion channels...")

# Extract unique channel names from parameter names
# Common patterns:
#   - ChannelName_parameter (e.g., NaTa_t_gbar)
#   - parameter_ChannelName (e.g., gbar_NaTa_t)

channels_found = set()

for param in channel_params:
    # Try to extract channel name
    parts = param.split('_')
    
    # Pattern 1: ChannelName_parameter (take first part)
    if len(parts) >= 2:
        # Common channel prefixes
        common_channels = ['Ca_HVA', 'Ca_LVAst' , 'Ca', 'cad_cleaned', 'cad', 'CaDynamics_E2', 'lh','lm', 'K_Pst', 'K_Tst','NaTa_t', 'NaTs2_t', 'NaTs2_t', 'SKv3_1']
        
        for channel in common_channels:
            if channel in param:
                channels_found.add(channel)
                # break
    
    # Pattern 2: gbar_ChannelName (take last part)
    if param.startswith('gbar_') or param.startswith('g_'):
        channel_name = '_'.join(parts[1:])
        if channel_name:
            channels_found.add(channel_name)

print(f"\n  Found {len(channels_found)} unique channels:")
for channel in sorted(channels_found):
    print(f"    - {channel}")

# ========================================
# LIST ALL CHANNEL PARAMETERS
# ========================================
print("\n4. Listing all channel parameters...")

print("\n  Channel-related parameters:")
for i, param in enumerate(sorted(channel_params)):
    print(f"    {i+1:2d}. {param}")

# ========================================
# ANALYZE CHANNEL DISTRIBUTION
# ========================================
print("\n5. Analyzing channel distribution across compartments...")

# For each channel parameter, check if it varies across compartments
varying_params = {}

for param in channel_params:
    values = cell.nodes[param].to_numpy()
    unique_values = np.unique(values)
    
    if len(unique_values) > 1:
        varying_params[param] = {
            'min': values.min(),
            'max': values.max(),
            'mean': values.mean(),
            'std': values.std(),
            'unique_values': len(unique_values)
        }

if varying_params:
    print(f"\n  Parameters that vary across compartments ({len(varying_params)}):")
    for param, stats in sorted(varying_params.items()):
        print(f"\n    {param}:")
        print(f"      Range: {stats['min']:.6f} to {stats['max']:.6f}")
        print(f"      Mean: {stats['mean']:.6f}, Std: {stats['std']:.6f}")
        print(f"      Unique values: {stats['unique_values']}")
else:
    print("\n  All channel parameters are uniform across compartments")

# ========================================
# CHECK FOR CONDUCTANCES (gbar parameters)
# ========================================
print("\n6. Checking conductance parameters (gbar)...")

gbar_params = [p for p in channel_params if 'gbar' in p.lower() or p.startswith('g')]

if gbar_params:
    print(f"\n  Found {len(gbar_params)} conductance parameters:")
    
    for param in sorted(gbar_params):
        values = cell.nodes[param].to_numpy()
        non_zero = values[values != 0]
        
        if len(non_zero) > 0:
            print(f"\n    {param}:")
            print(f"      Non-zero compartments: {len(non_zero)}/{len(values)}")
            print(f"      Range: {non_zero.min():.6f} to {non_zero.max():.6f}")
            print(f"      Mean (non-zero): {non_zero.mean():.6f}")
        else:
            print(f"\n    {param}:")
            print(f"      All values are zero (channel not present)")
else:
    print("\n  No conductance parameters found")

# ========================================
# SUMMARY TABLE
# ========================================
print("\n7. Creating summary...")

summary_data = []

for channel in sorted(channels_found):
    # Find all parameters for this channel
    channel_params_list = [p for p in channel_params if channel in p]
    
    # Find gbar if exists
    gbar_param = None
    for p in channel_params_list:
        if 'gbar' in p.lower():
            gbar_param = p
            break
    
    if gbar_param:
        values = cell.nodes[gbar_param].to_numpy()
        non_zero = values[values != 0]
        
        summary_data.append({
            'Channel': channel,
            'Parameters': len(channel_params_list),
            'Gbar param': gbar_param,
            'Present in': f"{len(non_zero)}/{len(values)} comps",
            'Max gbar': f"{non_zero.max():.6f}" if len(non_zero) > 0 else "0"
        })
    else:
        summary_data.append({
            'Channel': channel,
            'Parameters': len(channel_params_list),
            'Gbar param': 'N/A',
            'Present in': 'Unknown',
            'Max gbar': 'N/A'
        })

if summary_data:
    df_summary = pd.DataFrame(summary_data)
    
    print("\n" + "="*60)
    print("CHANNEL SUMMARY TABLE")
    print("="*60)
    print(df_summary.to_string(index=False))
    print("="*60)

# ========================================
# SAVE DETAILED INFO
# ========================================
print("\n8. Saving detailed information...")

with open('output/jaxley_channel_info.txt', 'w') as f:
    f.write("="*60 + "\n")
    f.write("JAXLEY MODEL CHANNEL INFORMATION\n")
    f.write("="*60 + "\n\n")
    
    f.write(f"Model: {cell}\n")
    f.write(f"Branches: {len(list(cell.branches))}\n")
    f.write(f"Compartments: {len(list(cell.nodes))}\n\n")
    
    f.write("CHANNELS FOUND:\n")
    for channel in sorted(channels_found):
        f.write(f"  - {channel}\n")
    
    f.write(f"\nTOTAL CHANNELS: {len(channels_found)}\n\n")
    
    f.write("ALL CHANNEL PARAMETERS:\n")
    for param in sorted(channel_params):
        f.write(f"  - {param}\n")
    
    f.write(f"\nTOTAL PARAMETERS: {len(channel_params)}\n\n")
    
    if summary_data:
        f.write("\nSUMMARY TABLE:\n")
        f.write(df_summary.to_string(index=False))
        f.write("\n")
    
    f.write("\n" + "="*60 + "\n")

print("  ✓ Saved to: jaxley_channel_info.txt")

# ========================================
# CREATE VISUALIZATION
# ========================================
print("\n9. Creating visualization...")

if gbar_params:
    # Plot conductance distributions
    n_params = len(gbar_params)
    n_cols = 3
    n_rows = (n_params + n_cols - 1) // n_cols
    
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 4*n_rows))
    if n_rows == 1:
        axes = axes.reshape(1, -1)
    
    for idx, param in enumerate(gbar_params):
        row = idx // n_cols
        col = idx % n_cols
        ax = axes[row, col]
        
        values = cell.nodes[param].to_numpy()
        non_zero = values[values != 0]
        
        if len(non_zero) > 0:
            ax.hist(non_zero, bins=30, color='blue', alpha=0.7, edgecolor='black')
            ax.set_title(f"{param}\n{len(non_zero)}/{len(values)} compartments", fontsize=10)
            ax.set_xlabel('Conductance (S/cm²)', fontsize=9)
            ax.set_ylabel('Count', fontsize=9)
            ax.grid(True, alpha=0.3)
        else:
            ax.text(0.5, 0.5, 'All zeros\n(not present)', 
                   ha='center', va='center', transform=ax.transAxes)
            ax.set_title(param, fontsize=10)
    
    # Hide empty subplots
    for idx in range(len(gbar_params), n_rows * n_cols):
        row = idx // n_cols
        col = idx % n_cols
        axes[row, col].axis('off')
    
    plt.tight_layout()
    plt.savefig('output/jaxley_channel_distribution.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    print("  ✓ Saved plot: jaxley_channel_distribution.png")

# ========================================
# FINAL SUMMARY
# ========================================
print("\n" + "="*60)
print("INSPECTION COMPLETE!")
print("="*60)
print(f"\nFound:")
print(f"  {len(channels_found)} ion channels")
print(f"  {len(channel_params)} channel parameters")
print(f"  {len(gbar_params)} conductance parameters")

print(f"\nChannels in model:")
for channel in sorted(channels_found):
    print(f"  ✓ {channel}")

print(f"\nOutput files:")
print(f"  - jaxley_channel_info.txt (detailed info)")
if gbar_params:
    print(f"  - jaxley_channel_distribution.png (visualizations)")

print("="*60)