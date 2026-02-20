from neuron import h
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

# exporter = h.Import3d_SWC_write()
# exporter.input(cell)
# exporter.write("test_cell.swc")
cell = getattr(h, template_name)(1)
soma = cell.soma[0]


# 2. IMPORTANT: Map the abstract topology to 3D coordinates
# Without this, h.allsec() might have data, but the SWC will be empty/invalid
h.define_shape()

# 3. Export to SWC
from hoc2swc import neuron2swc
try:
    neuron2swc(f"{output_path}/morphology_export_02.swc")
    print(f"✓ SWC successfully written to {output_path}/morphology_export_02.swc")
except Exception as e:
    print(f"Export failed: {e}")